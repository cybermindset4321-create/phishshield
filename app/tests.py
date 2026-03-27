from django.test import TestCase

from .services import classify_email


class ClassificationServiceTests(TestCase):
    def test_legitimate_message(self):
        verdict, score, _ = classify_email("Meeting moved to Monday at 10 AM.")
        self.assertEqual(verdict, "Legitimate")
        self.assertLess(score, 20)

    def test_phishing_message(self):
        verdict, score, _ = classify_email(
            "Urgent: verify your account now at http://account-check.example.com"
        )
        self.assertEqual(verdict, "Phishing")
        self.assertGreaterEqual(score, 20)

    def test_malicious_message(self):
        verdict, score, _ = classify_email(
            "Open attached file report.docm and enable macros to view details."
        )
        self.assertEqual(verdict, "Malicious")
        self.assertGreaterEqual(score, 45)
