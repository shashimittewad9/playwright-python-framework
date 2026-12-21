# Playwright + Python test automation framework

[![tests](https://github.com/shashimittewad9/playwright-python-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/shashimittewad9/playwright-python-framework/actions/workflows/tests.yml)
[![Allure report](https://img.shields.io/badge/Allure-live%20report-orange)](https://shashimittewad9.github.io/playwright-python-framework/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**Live test report:** https://shashimittewad9.github.io/playwright-python-framework/ (updated after every run on `main` and every night)

UI and API test automation built with **Playwright**, **pytest** and the **Page Object Model**.
It tests the public demo shop [Sauce Demo](https://www.saucedemo.com) (UI) and the
[Restful Booker](https://restful-booker.herokuapp.com) API.

## What it shows

| Area | How |
|---|---|
| Page Object Model | `pages/`: every locator lives in a page class; tests read as user steps |
| Fixtures | `conftest.py`: settings, page objects, API client, a logged-in session |
| Faster UI tests | Logs in once per worker and reuses the saved session (`storage_state`) |
| API testing | Playwright `APIRequestContext` with a small client layer (`utils/api_client.py`) |
| Contract tests | JSON Schema checks on API responses (`schemas/`, `tests/api/test_booking_contract.py`) |
| Config per environment | `config/qa.env`, `config/staging.env`, picked with `ENV=` |
| Data-driven tests | JSON files in `test_data/` and `pytest.mark.parametrize` |
| Tags | `smoke`, `regression`, `ui`, `api`, `contract` markers |
| Parallel runs and retries | `pytest-xdist` (`-n auto`) and `pytest-rerunfailures` |
| Reporting | Allure results, screenshot on failure, Playwright trace on failure |
| Logging | Python `logging` to `reports/test-run.log` |
| CI | GitHub Actions: lint, then Chromium and Firefox in parallel, then the Allure report, published to GitHub Pages; also runs every night |
| Docker | Runs the same way anywhere with the official Playwright image |

## Project structure

```
playwright-python-framework/
├── config/              # settings.py + one .env file per environment
├── pages/               # base_page.py and one class per page
├── tests/
│   ├── ui/              # login, inventory, checkout
│   └── api/             # booking create, read, update, delete + contract tests
├── schemas/             # JSON Schemas for API contract tests
├── test_data/           # users.json, checkout.json, booking.json
├── utils/               # logger, data loader, API client
├── conftest.py          # shared fixtures and failure screenshots
├── pytest.ini           # markers, Allure output, log file
├── Dockerfile
└── .github/workflows/tests.yml
```

## Run it locally

You need **Python 3.11 or newer** and **Git**. Playwright downloads its own browsers.

**1. Get the code**

```bash
git clone https://github.com/shashimittewad9/playwright-python-framework.git
cd playwright-python-framework
```

**2. Create a virtual environment and install**

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m playwright install chromium
```

macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m playwright install chromium
```

**3. Run the tests**

```bash
pytest                              # all tests, headless Chromium
pytest -m smoke                     # quick checks only
pytest -m api                       # API tests only
pytest -m contract                  # API contract (schema) tests only
pytest --headed --slowmo 500        # watch the browser
pytest -n auto                      # run in parallel
pytest --browser firefox            # another browser (install it first)
```

Switch environment: `ENV=staging pytest` on macOS or Linux, `$env:ENV="staging"; pytest` in PowerShell.

**4. See the report**

Install the [Allure CLI](https://allurereport.org/docs/install/), then:

```bash
allure serve reports/allure-results
```

A failed UI test keeps a screenshot in Allure. Add `--tracing retain-on-failure` and open the
trace with `playwright show-trace test-results/<test>/trace.zip`.

## Run it in Docker

```bash
docker build -t pw-python-tests .
docker run --rm pw-python-tests
```

## CI

Every push to `main`, and a nightly run at 8:00 IST, runs lint, then the suite on Chromium and
Firefox in parallel. The merged Allure report (with the pass-rate trend across runs) is published to
[GitHub Pages](https://shashimittewad9.github.io/playwright-python-framework/).

To run one group by hand: **Actions** > **tests** > **Run workflow**, and type a marker such as
`smoke`, `api` or `contract`.

## Author

Shashikant Mittewad, Senior SDET / QA Automation Engineer
[Portfolio](https://shashimittewad9.github.io/) · [LinkedIn](https://www.linkedin.com/in/shashikant-mittewad)

## License

MIT, see [LICENSE](LICENSE).
