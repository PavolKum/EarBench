import random
import unittest
from score import design, match, ratings, demo


class TestScore(unittest.TestCase):
    def setUp(self):
        self.key = design(random.Random(540))
        self.perfect = ''.join(k[3] for k in self.key['abx'])

    def test_controls(self):
        opposite = self.perfect.translate(str.maketrans('AB', 'BA'))
        self.assertEqual(match(self.key, opposite)['correct'], 0)
        flipped = ''.join(a if k[2] else b for a,b,k in zip(self.perfect, opposite, self.key['abx']))
        result = match(self.key, flipped)
        self.assertEqual((result['percent'], result['sham_matches']), (100, 0))
        self.assertEqual(result['per_recording'], [96]*8)

    def test_invalid(self):
        for text in ['A'*799, 'B'*894, 'X'*800]:
            with self.assertRaises(ValueError):
                match(self.key, text)
        self.key['abx'][0] = self.key['abx'][1]
        with self.assertRaises(ValueError):
            match(self.key, self.perfect)

    def test_blind_labels(self):
        for mode, col in [('fidelity', 2), ('preference', 3)]:
            text = '\n'.join(' '.join('100' if r == 999 else '5' for r in k[col])
                             for k in self.key['groups'])
            r = ratings(self.key, text, mode)
            self.assertEqual(r['original_wins'][32], 64)
            self.assertEqual(r['repeated_set'], 64)
            for bad in [text[:-6], text.replace('100', '101'), text+'\n5']:
                with self.assertRaises(ValueError):
                    ratings(self.key, bad, mode)

    def test_demo(self):
        self.assertEqual(demo(), demo())
        self.assertEqual(demo()['hits_per_64'][32], 64)
