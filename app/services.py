import csv
import random
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SAMPLES_FILE = BASE_DIR / "testing_emails.csv"

PHISHING_PATTERNS = [
    r"urgent",
    r"verify",
    r"confirm.*account",
    r"suspended|suspension",
    r"bank details|pin|otp|password",
    r"gift cards?",
    r"click here",
    r"http://",
    r"login immediately",
]

MALICIOUS_PATTERNS = [
    r"\.exe\b",
    r"\.bat\b",
    r"\.js\b",
    r"\.vbs\b",
    r"\.docm\b",
    r"\.xlsm\b",
    r"enable macros?|enable content",
    r"run setup",
]


def classify_email(email_text: str):
    text = (email_text or "").lower()
    phishing_score = 0
    malware_score = 0
    flags = []

    for pattern in PHISHING_PATTERNS:
        if re.search(pattern, text):
            phishing_score += 12
            flags.append(f"phishing signal: {pattern}")

    for pattern in MALICIOUS_PATTERNS:
        if re.search(pattern, text):
            malware_score += 25
            flags.append(f"malware signal: {pattern}")

    if "http://" in text and "https://" not in text:
        phishing_score += 10
        flags.append("uses insecure http link")

    score = phishing_score + malware_score

    if malware_score >= 25:
        verdict = "Malicious"
    elif phishing_score >= 20:
        verdict = "Phishing"
    else:
        verdict = "Legitimate"

    return verdict, min(score, 100), flags


def get_random_sample_email():
    if not SAMPLES_FILE.exists():
        return ""

    with SAMPLES_FILE.open(encoding="utf-8", newline="") as csv_file:
        rows = list(csv.DictReader(csv_file))

    if not rows:
        return ""

    sample = random.choice(rows)
    return f"Subject: {sample.get('subject', '')}\n\n{sample.get('body', '')}"
