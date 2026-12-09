# Web Security Auditor

![Header and cookie check results](docs/screenshots/01-dashboard.png)

This app checks HTTP response headers and cookie settings from a file you import. It does not contact a website.

It is a small version of the **HTTP Headers Scanner** idea in the 70-project list (Foundations, overall item 2).

## Run

Requires Python 3.10 or later. In PowerShell:

~~~powershell
./start.ps1
~~~

Open http://127.0.0.1:8000 and load the sample response.

## Example

The sample has seven checks. Five pass. Permissions-Policy is missing, and one cookie needs review. Read each finding before changing a real site; the suggested settings depend on how that site works.

## Screenshots

### Summary
![Summary](docs/screenshots/01-dashboard.png)

### Cookie result
![Cookie finding](docs/screenshots/02-cookie-finding.png)

### Findings
![Findings](docs/screenshots/03-findings-review.png)

### Import
![Response import](docs/screenshots/04-import-response.png)

### History
![Saved reports](docs/screenshots/05-assessment-history.png)

## Tests and limits

Run python -m unittest discover -s tests -v. This is a small header check, not a full security review. It does not test TLS, redirects, or application code.

MIT License.