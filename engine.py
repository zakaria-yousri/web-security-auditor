def review(data):
    if not isinstance(data, dict):
        raise ValueError("Assessment must be an object")
    headers = data.get("headers", data)
    cookies = data.get("cookies", [])
    if not isinstance(headers, dict) or any(
        not isinstance(k, str) or not isinstance(v, str) for k, v in headers.items()
    ):
        raise ValueError("Headers must be an object with string names and values")
    if not isinstance(cookies, list) or any(not isinstance(c, dict) for c in cookies):
        raise ValueError("Cookies must be a list of cookie objects")
    normalized = {k.lower(): v.strip() for k, v in headers.items()}
    checks = [
        (
            "Content-Security-Policy",
            lambda v: bool(v),
            "Define a restrictive policy; start with default-src 'self'.",
        ),
        (
            "Strict-Transport-Security",
            lambda v: "max-age=" in v.lower(),
            "Enable HSTS with an appropriate max-age after HTTPS is confirmed.",
        ),
        (
            "X-Content-Type-Options",
            lambda v: v.lower() == "nosniff",
            "Set X-Content-Type-Options: nosniff.",
        ),
        (
            "Referrer-Policy",
            lambda v: bool(v),
            "Set a privacy-conscious Referrer-Policy.",
        ),
        (
            "Permissions-Policy",
            lambda v: bool(v),
            "Disable browser features the application does not need.",
        ),
    ]
    rows = []
    for name, check, advice in checks:
        value = normalized.get(name.lower(), "")
        passed = check(value) if value else False
        rows.append(
            [name, value or "Missing", "Pass" if passed else "Review", advice, "Header"]
        )
    for cookie in cookies:
        name = cookie.get("name", "(unnamed)")
        flags = {str(k).lower(): v for k, v in cookie.items()}
        missing = [
            flag for flag in ("secure", "httponly", "samesite") if not flags.get(flag)
        ]
        rows.append(
            [
                "Cookie: " + str(name),
                ", ".join(
                    k
                    for k in ("Secure", "HttpOnly", "SameSite")
                    if flags.get(k.lower())
                )
                or "No security flags",
                "Pass" if not missing else "Review",
                "Set " + ", ".join(missing) + " on session cookies.",
                "Cookie",
            ]
        )
    return ["Check", "Observed value", "Result", "Recommendation", "Category"], rows
