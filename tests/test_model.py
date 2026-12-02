import unittest

import torch

from zoka.model import ZokaGPT
from zoka.tokenizer import ByteTokenizer


class ByteTokenizerTests(unittest.TestCase):
    def test_arabic_and_english_round_trip(self):
        tokenizer = ByteTokenizer()
        sample = "أهلاً! Hello — Mostafa AI"
        self.assertEqual(tokenizer.decode(tokenizer.encode(sample)), sample)
        self.assertEqual(tokenizer.vocab_size, 256)


class TinyModelTests(unittest.TestCase):
    def setUp(self):
        torch.manual_seed(7)
        self.config = {
            "vocab_size": 256,
            "block_size": 16,
            "n_layer": 1,
            "n_head": 2,
            "n_embd": 16,
            "dropout": 0.0,
        }
        self.model = ZokaGPT(self.config)

    def test_forward_shape_and_loss(self):
        tokens = torch.randint(0, 256, (2, 8))
        logits, loss = self.model(tokens, tokens)
        self.assertEqual(tuple(logits.shape), (2, 8, 256))
        self.assertIsNotNone(loss)
        self.assertTrue(torch.isfinite(loss).item())

    def test_loss_supports_backpropagation(self):
        tokens = torch.randint(0, 256, (2, 8))
        _, loss = self.model(tokens, tokens)
        loss.backward()
        self.assertIsNotNone(self.model.token_embedding.weight.grad)

    def test_future_tokens_do_not_change_past_logits(self):
        self.model.eval()
        first = torch.tensor([[1, 2, 3, 4, 5, 6]])
        changed_future = torch.tensor([[1, 2, 3, 200, 201, 202]])
        logits_a, _ = self.model(first)
        logits_b, _ = self.model(changed_future)
        self.assertTrue(torch.allclose(logits_a[:, :3], logits_b[:, :3], atol=1e-6))

    def test_generation_adds_requested_number_of_tokens(self):
        self.model.eval()
        prompt = torch.tensor([[1, 2, 3]])
        generated = self.model.generate(prompt, max_new_tokens=4, temperature=1.0)
        self.assertEqual(tuple(generated.shape), (1, 7))


if __name__ == "__main__":
    unittest.main()
