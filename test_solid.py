import io
import sys
import unittest

# Import the module under test. The file `solid` is a script without a package; use importlib
import runpy
import types

# Load the script file (it has no .py extension) into a module-like object
ns = runpy.run_path(r"c:\Users\prath\OneDrive\Desktop\tasks\solid")
solid = types.SimpleNamespace(**ns)


class TestNotificationService(unittest.TestCase):
    def setUp(self):
        # create notifiers dict similar to how main does
        self.notifiers = {
            "email": solid.EmailNotifier(),
            "sms": solid.SMSNotifier(),
            "slack": solid.SlackNotifier(),
        }
        self.svc = solid.NotificationService(self.notifiers)

    def capture_output(self, func, *args, **kwargs):
        old_stdout = sys.stdout
        try:
            buffer = io.StringIO()
            sys.stdout = buffer
            func(*args, **kwargs)
            return buffer.getvalue()
        finally:
            sys.stdout = old_stdout

    def test_send_email(self):
        out = self.capture_output(self.svc.send, "email", "Test Email")
        self.assertIn("Sending email: Test Email", out)

    def test_send_sms(self):
        out = self.capture_output(self.svc.send, "sms", "Test SMS")
        self.assertIn("Sending SMS: Test SMS", out)

    def test_send_slack(self):
        out = self.capture_output(self.svc.send, "slack", "Test Slack")
        self.assertIn("Sending Slack message: Test Slack", out)

    def test_unknown_channel_raises(self):
        with self.assertRaises(ValueError):
            self.svc.send("fax", "Should fail")


if __name__ == "__main__":
    unittest.main()
