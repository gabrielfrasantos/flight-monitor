import csv
import datetime as dt
from dataclasses import replace

import pytest

import engines
import flight_monitor as fm
from engines import GoogleScrapeEngine, Offer, Search, SweepResult, sweep

D1 = dt.date(2027, 3, 1)


def search(**kw):
    base = {
        "origin": "AMS",
        "destination": "GRU",
        "airlines": (),
        "max_stops": 1,
        "start": D1,
        "end": dt.date(2027, 3, 3),
        "stay_days": 15,
        "step_days": 1,
        "currencies": ("EUR",),
    }
    base.update(kw)
    return fm.build_search(**base)


def offer(price, day=1, **kw):
    d = dt.date(2027, 3, day)
    base = {"airline": "KL + AF", "stops": 1, "out_dep_time": "07:25", "via": "CDG"}
    base.update(kw)
    return Offer("EUR", d, d + dt.timedelta(days=15), float(price), **base)


@pytest.fixture
def sent(monkeypatch):
    mails = []
    monkeypatch.setattr(
        fm, "send_email", lambda to, subject, body: mails.append((to, subject, body))
    )
    return mails


def fake_sweep(monkeypatch, offers):
    monkeypatch.setattr(
        fm, "sweep", lambda *a, **k: SweepResult(offers=list(offers), engine="google-scrape")
    )


def test_parse_children():
    assert fm.parse_children("6, 9") == (6, 9)
    assert fm.parse_children("") == ()
    with pytest.raises(ValueError):
        fm.parse_children("1")
    with pytest.raises(ValueError):
        fm.parse_children("12")


@pytest.mark.parametrize(
    "kw, needle",
    [
        ({"adults": 0}, "adult"),
        ({"adults": 1, "infants_on_lap": 2}, "lap"),
        ({"cabin": "luxury"}, "cabin"),
        ({"adults": 5, "children": (3, 4, 5, 6, 7)}, "9 passengers"),
    ],
)
def test_party_validation(kw, needle):
    with pytest.raises(ValueError, match=needle):
        search(**kw)


def test_party_label():
    s = search(adults=2, children=(6,), infants_on_lap=1, cabin="premium-economy")
    assert s.party == "2 adults, 1 child (6), 1 infant(s) on lap, premium-economy"
    assert not s.single_adult_economy
    assert search().single_adult_economy


def test_search_from_settings_reads_party_and_tolerates_old_settings():
    s = fm.search_from_settings({**fm.DEFAULTS, "adults": 2, "children": "6,9"})
    assert (s.adults, s.children) == (2, (6, 9))
    old = {k: v for k, v in fm.DEFAULTS.items() if k not in ("adults", "children", "cabin")}
    assert fm.search_from_settings(old).party == "1 adult, economy"


def test_upcoming_skips_past_dates_on_the_step_grid():
    s = search(start=dt.date(2027, 1, 1), end=dt.date(2027, 1, 31), step_days=2)
    ahead = fm.upcoming(s, today=dt.date(2027, 1, 4))
    assert ahead is not None and ahead.start == dt.date(2027, 1, 5)
    assert fm.upcoming(s, today=dt.date(2026, 12, 20)) is s
    assert fm.upcoming(s, today=dt.date(2027, 1, 31)) is None


def test_old_history_files_gain_the_new_columns(data_dir):
    data_dir.mkdir(parents=True)
    old = ["checked_at", "currency", "depart", "return", "price", "out_dep_time"]
    with fm.HISTORY_CSV.open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([old, ["2026-10-22T08:04:53", "EUR", "a", "b", "1038.0", "20:55"]])
    fm.append_rows(fm.HISTORY_CSV, fm.HIST_FIELDS, [fm.offer_row(offer(732), "now", "p")])
    with fm.HISTORY_CSV.open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert list(rows[0]) == fm.HIST_FIELDS
    assert rows[0]["price"] == "1038.0" and rows[0]["via"] == ""
    assert (rows[1]["airline"], rows[1]["stops"], rows[1]["via"]) == ("KL + AF", "1", "CDG")


def test_unknown_history_header_is_kept_aside(data_dir):
    data_dir.mkdir(parents=True)
    fm.HISTORY_CSV.write_text("something,else\n1,2\n", encoding="utf-8")
    fm.append_rows(fm.HISTORY_CSV, fm.HIST_FIELDS, [fm.offer_row(offer(732), "now")])
    assert len(list(data_dir.glob("price_history.old-*.csv"))) == 1
    assert fm.HISTORY_CSV.read_text(encoding="utf-8").startswith(",".join(fm.HIST_FIELDS))


def test_target_flag_details_and_links(data_dir, monkeypatch, sent):
    fake_sweep(monkeypatch, [offer(1100, day=1), offer(995, day=2), offer(1010, day=3)])
    s = search(adults=2, children=(6,))
    r = fm.run_monitor(s, recipient="me@x.y", target_eur=1000)

    assert r.target_hit
    ((_, subject, body),) = sent
    assert subject.startswith("[TARGET] [LOW] AMS-GRU EUR 995")
    assert "TARGET €1000: HIT" in body
    assert "Passengers: 2 adults, 1 child (6), economy." in body
    assert "(KL + AF, 1 stop via CDG, dep 07:25)" in body
    assert body.index("1. 2027-03-02") < body.index("2. 2027-03-03") < body.index("3. 2027-03-01")
    assert "/ams/gru/270302/270317/?adultsv2=2&" in body and "childrenv2=6" in body
    with fm.RUNS_CSV.open(encoding="utf-8") as f:
        (run,) = list(csv.DictReader(f))
    assert (run["target_hit"], run["low_eur_via"]) == ("1", "CDG")


def test_target_missed_reports_the_gap(data_dir, monkeypatch, sent):
    fake_sweep(monkeypatch, [offer(1100)])
    r = fm.run_monitor(search(), recipient="me@x.y", target_eur=1000)
    assert not r.target_hit
    ((_, subject, body),) = sent
    assert not subject.startswith("[TARGET]") and "TARGET €1000: not yet, €100 above" in body


def test_low_email_policy_includes_target_hits():
    r = fm.RunResult(search(), light="NORMAL", target_hit=True)
    r.best["EUR"] = offer(995)
    assert fm.wants_email(r, "low")


def test_skyscanner_url_party_and_cabin():
    s = search(adults=2, children=(6, 9), infants_on_lap=1, cabin="business", max_stops=0)
    url = engines.skyscanner_url(s, D1)
    assert url.startswith("https://www.skyscanner.net/transport/flights/ams/gru/270301/270316/?")
    assert "adultsv2=2" in url and "childrenv2=6|9|1" in url
    assert "cabinclass=business" in url and "preferdirects=true" in url


def test_auto_skips_engines_that_cannot_price_the_party(monkeypatch):
    calls = []

    def fake_offers(self, search, stop=None):
        calls.append(self.key)
        return iter([])

    monkeypatch.setattr(engines.Engine, "offers", fake_offers)
    monkeypatch.setattr(engines.GoogleCalendarEngine, "offers", fake_offers)
    monkeypatch.setenv("TRAVELPAYOUTS_TOKEN", "t")
    family = Search("AMS", "GRU", D1, D1, 15, adults=2, children=(6,))
    sweep(family)
    assert "travelpayouts" not in calls
    result = sweep(family, "travelpayouts")
    assert "one-adult economy" in result.failure


class _Resp:
    def __init__(self, text):
        self.text, self.url = text, "https://www.google.com/travel/flights"


class _Client:
    def __init__(self, pages):
        self.pages, self.calls = list(pages), 0

    def get(self, url, params=None):
        self.calls += 1
        return _Resp(self.pages.pop(0))


RESULTS = '<html><script class="ds:1">AF_initDataCallback({data:[]});</script></html>'
NO_RESULTS = "<html><script>nothing</script></html>"


def test_scrape_retries_until_the_results_block_comes(monkeypatch):
    monkeypatch.setattr(engines, "RETRY_BACKOFF", 0)
    e = GoogleScrapeEngine()
    e._http = _Client([NO_RESULTS, NO_RESULTS, RESULTS])
    assert e._results_page("u", {}) == RESULTS and e._http.calls == 3


def test_scrape_missing_results_is_an_error_not_no_flights(monkeypatch):
    monkeypatch.setattr(engines, "RETRY_BACKOFF", 0)
    e = GoogleScrapeEngine()
    e._http = _Client([NO_RESULTS] * engines.RESULTS_ATTEMPTS)
    with pytest.raises(RuntimeError, match="results block missing"):
        e._results_page("u", {})


@pytest.mark.parametrize("t, out", [((7,), "07:00"), ((19, 5), "19:05"), (None, "--:--")])
def test_hhmm(t, out):
    assert engines._hhmm(t) == out


def test_google_link_carries_party_and_cabin():
    url = engines.google_flights_url(replace(search(), adults=2, cabin="business"), D1)
    assert url.startswith("https://www.google.com/travel/flights?tfs=") and "curr=EUR" in url


def test_calendar_chunks_respect_the_fli_limit():
    chunks = engines.GoogleCalendarEngine.chunks(dt.date(2027, 1, 1), dt.date(2027, 10, 31))
    assert chunks[0] == (dt.date(2027, 1, 1), dt.date(2027, 4, 3))
    assert all((hi - lo).days + 1 <= 93 for lo, hi in chunks)
    assert chunks[-1][1] == dt.date(2027, 10, 31) and len(chunks) == 4
    assert all(
        b[0] - a[1] == dt.timedelta(days=1) for a, b in zip(chunks, chunks[1:], strict=False)
    )


def test_calendar_searches_each_chunk_with_aligned_segments(monkeypatch):
    import fli.search

    seen = []

    class FakeSearchDates:
        def search(self, filters, currency=None):
            seen.append(
                (filters.from_date, filters.to_date, filters.flight_segments[0].travel_date)
            )
            return []

    monkeypatch.setattr(fli.search, "SearchDates", FakeSearchDates)
    s = Search(
        "AMS",
        "GRU",
        dt.date(2027, 1, 1),
        dt.date(2027, 10, 31),
        15,
        max_stops=1,
        adults=2,
        children=(2,),
        currencies=("EUR",),
    )
    e = engines.GoogleCalendarEngine()
    assert list(e.offers(s)) == [] and e.errors == 0
    assert len(seen) == 4 and all(lo == seg for lo, _, seg in seen)
    assert seen[0][:2] == ("2027-01-01", "2027-04-03")
