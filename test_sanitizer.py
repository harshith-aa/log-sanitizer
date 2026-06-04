import unittest
import re
from sanitizer import highlight_and_scrub

class TestPrivacySanitizer(unittest.TestCase):

    def test_ip_masking(self):
        """Verify standard IPv4 loop patterns are intercepted."""
        raw = "Error logged from system gateway 192.168.1.100 active."
        clean = highlight_and_scrub(raw, mask_style="TEST", colorize=False)
        self.assertIn("[TEST: IP]", clean)
        self.assertNotIn("192.168.1.100", clean)

    def test_email_masking(self):
        """Verify network communication profile email records are scrubbed."""
        raw = "Contact the systems group at admin@company.com immediately."
        clean = highlight_and_scrub(raw, mask_style="TEST", colorize=False)
        self.assertIn("[TEST: EMAIL]", clean)
        self.assertNotIn("admin@company.com", clean)

    def test_custom_mask_tag(self):
        """Verify the custom substitution token architecture formats properly."""
        raw = "Target link 10.0.0.1 closed."
        clean = highlight_and_scrub(raw, mask_style="HIDDEN", colorize=False)
        self.assertIn("[HIDDEN: IP]", clean)

if __name__ == '__main__':
    unittest.main()
