from urllib.parse import urlparse
import ipaddress
import re

SUSPICIOUS_WORDS = [
    "login", "verify", "update", "password",
    "account", "banking", "secure", "signin",
    "wallet", "confirm"
]

SHORTENERS = {
    "bit.ly", "tinyurl.com", "t.co",
    "is.gd", "cutt.ly"
}


def analyze_url(raw_url):
    url = raw_url.strip()

    if not url or len(url) > 2048:
        return {
            "score": 0,
            "status": "Invalid URL",
            "reasons": ["Enter a valid URL."]
        }

    if any(ord(char) < 32 for char in url):
        return {
            "score": 0,
            "status": "Invalid URL",
            "reasons": ["URL contains invalid characters."]
        }

    if not re.match(r"^https?://", url, re.I):
        url = "https://" + url

    try:
        parsed = urlparse(url)
        hostname = parsed.hostname

        if not hostname or not parsed.netloc:
            raise ValueError("Invalid hostname")

        if parsed.username or parsed.password:
            raise ValueError("URL contains embedded credentials")

        host = hostname.lower().rstrip(".")

        if not host or "." not in host:
            raise ValueError("Invalid domain")

    except ValueError:
        return {
            "score": 0,
            "status": "Invalid URL",
            "reasons": ["The URL format is invalid or contains embedded credentials."]
        }

    score = 0
    reasons = []

    def flag(points, message):
        nonlocal score
        score += points
        reasons.append(message)

    # Check HTTPS
    if parsed.scheme.lower() != "https":
        flag(15, "The URL does not use HTTPS.")

    # Check IP address instead of domain
    try:
        ipaddress.ip_address(host)
        flag(30, "The website uses an IP address instead of a domain.")
    except ValueError:
        pass

    # Check punycode domains
    if "xn--" in host:
        flag(25, "The domain contains encoded international characters.")

    # Check excessive subdomains
    if len(host.split(".")) > 4:
        flag(15, "The URL contains an unusually large number of subdomains.")

    # Check suspicious keywords
    for word in SUSPICIOUS_WORDS:
        if word in url.lower():
            flag(5, f"Suspicious keyword detected: {word}")
            break

    # Check URL shortening services
    if host in SHORTENERS:
        flag(20, "The URL uses a link-shortening service.")

    # Check unusual URL length
    if len(url) > 100:
        flag(10, "The URL is unusually long.")

    # Check multiple hyphens in domain
    if host.count("-") >= 3:
        flag(10, "The domain contains many hyphens.")

    # Final score
    score = min(score, 100)

    if score >= 50:
        status = "High Risk"
    elif score >= 20:
        status = "Suspicious"
    else:
        status = "Low Risk"

    if not reasons:
        reasons.append("No suspicious patterns were detected by these checks.")

    return {
        "score": score,
        "status": status,
        "reasons": reasons
    }