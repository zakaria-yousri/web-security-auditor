# Web Security Auditor

Local assessment of imported HTTP response headers and cookies. It never contacts an external target.

### Assessment overview

The score card summarizes the imported response checks and the current review count.

![Assessment overview](docs/screenshots/01-dashboard.png)

**Project-list connection:** closest to **HTTP Headers Scanner**, Foundations, section item **#2** and overall item **#2** in the current list. This consumes a response capture; it does not fetch a live target.

## Features

- Five HTTP security-header checks with observed values and recommendations.
- Secure, HttpOnly, and SameSite checks for supplied cookies.
- Findings filters, SQLite history, and CSV export.

## Run on Windows

Requires Python 3.10+. In PowerShell:

~~~powershell
./start.ps1
~~~

Open http://127.0.0.1:8000. Import an object with headers and optional cookies. The first run installs dependencies. Reports are stored locally in runs.db.

## Assessment example

- **Observation:** the bundled response scores 71/100; five of seven checks pass. Permissions-Policy is missing and the preferences cookie lacks flags.
- **Evidence:** each row shows observed header or cookie attributes, pass/review status, and remediation advice. Reproduce from sample.json.
- **Inference:** confirm required browser features and cookie behavior with the application owner before changing policy.
- **Limit:** this input-only check does not inspect TLS negotiation, redirects, runtime behavior, or application logic. The score is not a complete security rating and does not establish exploitability.

## Result summary

The score is calculated from the checks assessed. Missing data stays a review result; assessment history and CSV exports are local.

## Method and limitations

CSP must be present, HSTS must include max-age, X-Content-Type-Options must equal nosniff, and Referrer-Policy and Permissions-Policy must be present. Supplied cookies pass only when Secure, HttpOnly, and SameSite are set. Keep this educational tool bound to localhost; it has no authentication or production deployment controls.

## API and tests

GET /api/sample · POST /api/analyze · GET /api/history · GET /api/runs/{id} · GET /api/export/{id}

~~~powershell
python -m unittest discover -s tests -v
~~~

See STUDY_GUIDE.md. MIT License.

## Screenshots

Captured from the running application at 1920 × 1080.

![Assessment overview](docs/screenshots/01-dashboard.png)

### Cookie finding

The preferences cookie is shown with the missing security attributes that need review.

![Cookie finding](docs/screenshots/02-cookie-finding.png)

### Findings review

This filter focuses the assessor on checks that did not pass.

![Findings review](docs/screenshots/03-findings-review.png)

### Response import

The app accepts a local response capture instead of fetching a live website.

![Response import](docs/screenshots/04-import-response.png)

### Assessment history

Saved local reviews can be reopened and exported for follow-up.

![Assessment history](docs/screenshots/05-assessment-history.png)
