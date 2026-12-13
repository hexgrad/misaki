import unittest
from types import SimpleNamespace

from misaki.en import G2P, Lexicon


class TestSignedNumbers(unittest.TestCase):
    def setUp(self):
        self.g2p = G2P.__new__(G2P)
        self.g2p.nlp = lambda text: [SimpleNamespace(text=text, tag_='.', whitespace_='')]
        self.g2p.lexicon = Lexicon(british=False)
        self.g2p.fallback = None
        self.g2p.unk = '?'
        self.g2p.version = '2.0'

    def test_signed_number_with_punctuation_tag(self):
        for text in ('-1', '-.25'):
            with self.subTest(text=text):
                phonemes, _ = self.g2p.lexicon.get_number(text, None, True, '')
                self.assertEqual(self.g2p(text)[0], phonemes)

    def test_period_keeps_its_punctuation(self):
        self.assertEqual(self.g2p('.')[0], '.')
