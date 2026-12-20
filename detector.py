import re
from urllib.parse import urlsplit

SUSPICIOUS_EMAIL_PHRASES = (
    "verify your account",
    "account suspended",
    "click immediately",
    "urgent action required",
    "claim your prize",
    "confirm your password",
    "update your payment",
    "unusual activity",
)

def analyse_url(value):
    raw = value.strip()
    candidate = raw if "://" in raw else "https://" + raw

    try:
        parsed = urlsplit(candidate)
        hostname = parsed.hostname or ""
        # Reject malformed values and inputs that are not URL-like.
        if not hostname or "." not in hostname:
            return {
                "status": "Needs Caution",
                "score": 15,
                "indicators": ["The input does not look like a complete domain name."],
                "note": "This simple prototype cannot verify whether a website is genuine."
            }
    except ValueError:
        return {
            "status": "Needs Caution",
            "score": 15,
            "indicators": ["The URL format could not be parsed."],
            "note": "This simple prototype cannot verify whether a website is genuine."
        }

    indicators = []
    score = 0
    host = hostname.lower()

    if parsed.scheme.lower() != "https":
        indicators.append("The URL does not use HTTPS.")
        score += 15
    if "@" in parsed.netloc:
        indicators.append("The URL contains an @ symbol in its address section.")
        score += 20
    if re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", host):
        indicators.append("The address uses an IP number instead of a domain name.")
        score += 25
    if host.startswith("xn--") or ".xn--" in host:
        indicators.append("The domain contains an encoded internationalised label.")
        score += 20
    if host.count("-") >= 2:
        indicators.append("The domain contains multiple hyphens.")
        score += 10
    if len(raw) > 100:
        indicators.append("The URL is unusually long.")
        score += 10
    if parsed.username or parsed.password:
        indicators.append("The URL contains user-information fields.")
        score += 20

    return build_result(score, indicators)


def analyse_email(value):
    text = value.strip()
    lower = text.lower()
    indicators = []
    score = 0

    for phrase in SUSPICIOUS_EMAIL_PHRASES:
        if phrase in lower:
            indicators.append(f"Urgent or sensitive wording: “{phrase}”.")
            score += 15

    if re.search(r"https?://\S+", text, flags=re.IGNORECASE):
        indicators.append("The message contains a web link.")
        score += 15

    if re.search(r"\b(password|passcode|otp|bank details)\b", lower):
        indicators.append("The message mentions sensitive information.")
        score += 15

    if re.search(r"\b(within \d+ minutes|immediately|right now)\b", lower):
        indicators.append("The message uses time-pressure language.")
        score += 10

    return build_result(score, indicators)


def build_result(score, indicators):
    score = min(score, 100)
    if score >= 40:
        status = "Suspicious"
    elif score > 0:
        status = "Needs Caution"
    else:
        status = "No obvious warning signs"

    return {
        "status": status,
        "score": score,
        "indicators": indicators or ["No matching warning patterns were found."],
        "note": "This is a demonstration heuristic, not a guarantee of safety. Do not open or trust a link based only on this result."
    }


def analyse_text(value, scan_type):
    if scan_type == "url":
        return analyse_url(value)
    if scan_type == "email":
        return analyse_email(value)
    raise ValueError("Unsupported scan type")
