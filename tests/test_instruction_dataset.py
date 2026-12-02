import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_instruction_dataset import validate_record


class InstructionDatasetTests(unittest.TestCase):
    def test_valid_arabic_and_english_conversation(self):
        record = {
            "messages": [
                {"role": "user", "content": "ما عاصمة مصر؟"},
                {"role": "assistant", "content": "القاهرة."},
            ]
        }
        self.assertGreater(validate_record(record, 1), 0)

    def test_requires_user_and_assistant(self):
        record = {"messages": [{"role": "user", "content": "Hello"}]}
        with self.assertRaisesRegex(ValueError, "at least two"):
            validate_record(record, 1)

    def test_rejects_empty_message(self):
        record = {
            "messages": [
                {"role": "user", "content": " "},
                {"role": "assistant", "content": "Hello"},
            ]
        }
        with self.assertRaisesRegex(ValueError, "non-empty"):
            validate_record(record, 1)

    def test_requires_assistant_as_final_message(self):
        record = {
            "messages": [
                {"role": "user", "content": "Hello"},
                {"role": "assistant", "content": "Hi"},
                {"role": "user", "content": "Thanks"},
            ]
        }
        with self.assertRaisesRegex(ValueError, "final message"):
            validate_record(record, 1)


if __name__ == "__main__":
    unittest.main()
