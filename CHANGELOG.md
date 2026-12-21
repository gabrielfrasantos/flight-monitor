# Changelog

## [0.1.3](https://github.com/gabrielfrasantos/flight-monitor/compare/v0.1.2...v0.1.3) (2026-12-21)


### Bug Fixes

* **google-calendar:** split windows wider than fli's 93-date limit ([02b88e9](https://github.com/gabrielfrasantos/flight-monitor/commit/02b88e90375ab45960b32b3ab0cde16ffb41feb4))
* **google-calendar:** split windows wider than fli's 93-date limit ([f0fa744](https://github.com/gabrielfrasantos/flight-monitor/commit/f0fa7447e123e25e42eaac7a7d88290413b43420))

## [0.1.2](https://github.com/gabrielfrasantos/flight-monitor/compare/v0.1.1...v0.1.2) (2026-12-20)


### Features

* passengers, cabin, target flag, stopover airports and booking links ([8a981c6](https://github.com/gabrielfrasantos/flight-monitor/commit/8a981c6ae3ce22edcd4b8909866d7a39ec641d79))
* passengers, cabin, target flag, stopover airports and booking links ([b05a07e](https://github.com/gabrielfrasantos/flight-monitor/commit/b05a07eee7ea36653fb57f49aa401e3ec2191aa6))


### Bug Fixes

* **google-scrape:** don't treat a page without results as "no flights" ([b05a07e](https://github.com/gabrielfrasantos/flight-monitor/commit/b05a07eee7ea36653fb57f49aa401e3ec2191aa6))


### Build System

* **deps-dev:** Bump the dev-tools group across 1 directory with 3 updates ([41c91fe](https://github.com/gabrielfrasantos/flight-monitor/commit/41c91fe08157873941b2056bfbc11b2fa1f7f409))
* **deps-dev:** Bump the dev-tools group across 1 directory with 3 updates ([976e279](https://github.com/gabrielfrasantos/flight-monitor/commit/976e279fd5d46e43adb7342d6f18e0c2529f125f))
* **deps:** Bump actions/setup-python from 7.0.0 to 7.1.0 ([8d53fde](https://github.com/gabrielfrasantos/flight-monitor/commit/8d53fdee46306d1a8b7820a5b2a31ef65512b16a))
* **deps:** Bump actions/setup-python from 7.0.0 to 7.1.0 ([8b542c5](https://github.com/gabrielfrasantos/flight-monitor/commit/8b542c5330998262c1d19d35f2e1c89de372cea1))
* **deps:** Bump actions/upload-artifact from 7.0.1 to 7.0.2 ([3d850b6](https://github.com/gabrielfrasantos/flight-monitor/commit/3d850b6440a49f5d241c3b13d0f9606b53b4fc46))
* **deps:** Bump actions/upload-artifact from 7.0.1 to 7.0.2 ([2ac195d](https://github.com/gabrielfrasantos/flight-monitor/commit/2ac195d191b228c67ce7338ad221df7a867513ba))
* **deps:** Bump softprops/action-gh-release from 3.0.3 to 3.0.4 ([9df339a](https://github.com/gabrielfrasantos/flight-monitor/commit/9df339a28f4b39b64185d27d862269a902c5e25f))
* **deps:** Bump softprops/action-gh-release from 3.0.3 to 3.0.4 ([d819cfb](https://github.com/gabrielfrasantos/flight-monitor/commit/d819cfbe5953f1f7ba3032d2b7aff96efc2ae0b5))
* **deps:** Update protobuf requirement from &gt;=6.31 to &gt;=7.36.2 ([05db8da](https://github.com/gabrielfrasantos/flight-monitor/commit/05db8da5c8bbece29308789c85b71a29ee35bcf9))
* **deps:** Update pyside6 requirement from &gt;=6.6 to &gt;=6.12.0 ([f59188c](https://github.com/gabrielfrasantos/flight-monitor/commit/f59188cf40dc5432590cadb47700ff92d0130582))
* **deps:** Update pyside6 requirement from &gt;=6.6 to &gt;=6.12.0 ([6cec641](https://github.com/gabrielfrasantos/flight-monitor/commit/6cec6415228798ac6f9044967d55c4fb6651d0ed))

## [0.1.1](https://github.com/gabrielfrasantos/flight-monitor/compare/v0.1.0...v0.1.1) (2026-10-22)


### Features

* configurable origin, destination, airline, and stopovers ([211d04d](https://github.com/gabrielfrasantos/flight-monitor/commit/211d04d94248c927c5cbb856d31051486aa9044b))
* KLM-direct AMS&lt;-&gt;GRU flight price monitor ([b162282](https://github.com/gabrielfrasantos/flight-monitor/commit/b162282747d77ecf6147cefb0cf4f8e30bbf29ce))
* selectable price engines and a PySide6 GUI ([552ba62](https://github.com/gabrielfrasantos/flight-monitor/commit/552ba62a11cf178d820fab27da4223b6c342aeea))
* selectable price engines, GUI, and CI/release tooling ([61cc040](https://github.com/gabrielfrasantos/flight-monitor/commit/61cc0407e6609158719cb6c381bb25b6dae079d9))
* Windows installer, tray app with automatic runs, and email settings ([ea06150](https://github.com/gabrielfrasantos/flight-monitor/commit/ea06150463e8fbde021a5799266644dbc81a0f51))
* Windows installer, tray app with automatic runs, and email settings ([630ff24](https://github.com/gabrielfrasantos/flight-monitor/commit/630ff24c68f59614bee19ff5db53ab6773242a03))


### Bug Fixes

* detect the Google consent wall by hostname, not substring ([e8567a5](https://github.com/gabrielfrasantos/flight-monitor/commit/e8567a5df2ab521382be276497ca695f2302f2e0))
* handle empty results and route report email correctly ([86bd53f](https://github.com/gabrielfrasantos/flight-monitor/commit/86bd53f4fb9cc6961a60a4e2e19515db8571b728))
* password in the OS credential store, Windows single-instance hand-over, no code comments ([a092931](https://github.com/gabrielfrasantos/flight-monitor/commit/a09293170a5f00eb15a8c9cb1119ae26c930c3d4))


### Miscellaneous Chores

* make scripts/generate_icon.py executable ([415d487](https://github.com/gabrielfrasantos/flight-monitor/commit/415d487b1dd2f9a38d59d92098a2c47637e58c30))


### Continuous Integration

* add CI, CodeQL, Dependabot, release-please and agent docs ([dd179ab](https://github.com/gabrielfrasantos/flight-monitor/commit/dd179ab84a0aaa68dc3570fb4855f2b2b967aa16))


### Build System

* **deps-dev:** Bump the dev-tools group with 3 updates ([0030bf3](https://github.com/gabrielfrasantos/flight-monitor/commit/0030bf32ade58a31fd4ee6dba886952d73ba356a))
* **deps-dev:** Bump the dev-tools group with 3 updates ([701be88](https://github.com/gabrielfrasantos/flight-monitor/commit/701be88dd73e3c9b0c68b1809f9d44d283a5bd0c))
* **deps:** Update fast-flights requirement from &gt;=3.0.2 to &gt;=3.1.0 ([bf2e52c](https://github.com/gabrielfrasantos/flight-monitor/commit/bf2e52c697e79df19dde2963f20b76fce780833c))
* **deps:** Update fast-flights requirement from &gt;=3.0.2 to &gt;=3.1.0 ([04abaf7](https://github.com/gabrielfrasantos/flight-monitor/commit/04abaf748aea9251607cd6b027ae16349d947b44))
