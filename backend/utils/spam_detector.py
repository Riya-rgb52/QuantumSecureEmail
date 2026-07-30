import re


def detect_spam(subject, message):

    text = f"{subject} {message}".lower()

    spam_keywords = [
        "winner",
        "won",
        "prize",
        "lottery",
        "free money",
        "claim reward",
        "cash prize",
        "congratulations",
        "urgent",
        "act now",
        "limited time",
        "verify account",
        "account suspended",
        "click here",
        "claim now",
        "bank account",
        "password",
        "otp",
        "credit card",
        "debit card",
    ]

    phishing_keywords = [
        "verify your account",
        "confirm your identity",
        "login immediately",
        "account will be suspended",
        "update your password",
        "bank verification",
        "click the link",
    ]

    suspicious_links = re.findall(
        r"https?://[^\s]+",
        text
    )

    spam_matches = [
        word for word in spam_keywords
        if word in text
    ]

    phishing_matches = [
        word for word in phishing_keywords
        if word in text
    ]

    score = 0
    reasons = []

    # Spam keywords
    score += len(spam_matches) * 10

    if spam_matches:
        reasons.append(
            "Suspicious spam keywords detected"
        )

    # Phishing keywords
    score += len(phishing_matches) * 20

    if phishing_matches:
        reasons.append(
            "Possible phishing language detected"
        )

    # Links
    if suspicious_links:
        score += 20
        reasons.append(
            "Email contains a clickable link"
        )

    # Urgency
    urgency_words = [
        "urgent",
        "immediately",
        "act now",
        "today",
        "as soon as possible"
    ]

    urgency_found = [
        word for word in urgency_words
        if word in text
    ]

    if urgency_found:
        score += 15
        reasons.append(
            "Urgency-based language detected"
        )

    # Risk level
    if score >= 60:
        risk = "HIGH"
        is_spam = True

    elif score >= 30:
        risk = "MEDIUM"
        is_spam = True

    else:
        risk = "LOW"
        is_spam = False

    if not reasons:
        reasons.append(
            "No major spam or phishing indicators detected"
        )

    return {
        "risk": risk,
        "is_spam": is_spam,
        "score": score,
        "reason": "; ".join(reasons),
        "spam_keywords": spam_matches,
        "phishing_keywords": phishing_matches,
        "links_detected": suspicious_links
    }