# Study Guide: Web Security Auditor

## Request flow

The browser loads index.html through FastAPI. The interface fetches the bundled sample or accepts imported JSON, sends it to POST /api/analyze, and renders the returned result. The API saves analysis output in the SQLite runs table. /api/history lists runs, /api/runs/{id} reopens one, and /api/export/{id} returns CSV.

## Main backend functions

- app.py connect creates or opens runs.db and initializes the runs table. analyze enforces the record-count limit, calls the engine, and saves the result. The other routes read sample data, list and reopen reports, and export CSV.
- engine.py review validates input and applies the application rule. Invalid values raise ValueError, which the API turns into an HTTP 400 response.

## Input schema

An assessment has a headers map and an optional list of cookie objects.

## Analysis logic

review checks five headers and emits a result and remediation recommendation for each. Supplied cookies are checked for Secure, HttpOnly, and SameSite. The dashboard score is passed checks / all checks × 100, rounded to a whole number.

## Dashboard logic

The findings table supports text search and Pass/Review filtering. Selecting a row shows category, observed value, result, and guidance. Import submits captured JSON. History reopens SQLite reports, and download requests the matching CSV.

## Security concepts

- Validate data types and limits before processing.
- Use parameterized SQLite queries so values are not treated as SQL syntax.
- Use textContent in the browser to show imported values as text rather than executable markup.
- CSV formula-leading values are prefixed by the export route to reduce spreadsheet formula injection risk.
- The development server binds to localhost and has no authentication; do not expose it on a network.

Header presence and cookie flags cover a narrow checklist. This score is not a complete security rating; TLS and remote behavior are not tested.

## Interview walkthrough

Start with the analyze route. Explain how it validates the request, calls review, stores the report, and returns the run ID. Then walk through one analysis rule and one browser control. Explain one limitation so that the finding is presented with appropriate scope.
