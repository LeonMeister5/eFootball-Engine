"""Offline corpus integrity and calculation tests."""
import json
import re
import unittest
from pathlib import Path
from formulas import ball_speed
from choices import check_slots, gates

ROOT = Path(__file__).resolve().parents[1]


def load(name):
    return json.loads((ROOT / 'data' / (name + '.json')).read_text())


class Corpus(unittest.TestCase):
    def test_attributes(self):
        names = load('order')
        self.assertEqual(len(set(names)), 26)
        sources = load('sources')
        for name in names:
            d = load(name)
            self.assertIn(d['source'], sources)
            self.assertIn(d['review']['patch_source'], sources)
            if d['review']['major_source']:
                self.assertIn(d['review']['major_source'], sources)
            self.assertTrue(any('outputs' in m for m in d['mechanisms']), name)
            for m in d['mechanisms']:
                self.assertIn(m['status'], ('reported', 'conflict'))
                if 'outputs' in m:
                    self.assertEqual(len(m['outputs']), len(m['values']), m['id'])
                    self.assertTrue(m['unit'])
                    self.assertEqual(sorted(set(m['values'])), m['values'])
                for ref in m['evidence']:
                    self.assertIn(ref['source'], sources)

    def test_local_links(self):
        for path in [ROOT/'README.md', ROOT/'AGENTS.md', ROOT/'data/README.md',
                     ROOT/'evidence/README.md', *ROOT.glob('attributes/*.md'),
                     *ROOT.glob('docs/*.md')]:
            for link in re.findall(r'\]\(([^)]+)\)', path.read_text()):
                if not link.startswith(('https:', 'http:', '#')):
                    self.assertTrue((path.parent / link.split('#')[0]).exists(), (path,link))

    def test_slots(self):
        args = dict(native=['native'], kept=['a'], eligible=['a','b','c','d','e','f','native'])
        self.assertEqual(check_slots(**args, additions=['b','c','d','e']), 0)
        self.assertEqual(check_slots(**args, additions=['b']), 3)
        for bad in (['native'], ['a'], ['b','b'], ['x'], ['b','c','d','e','f']):
            with self.assertRaises(ValueError):
                check_slots(**args, additions=bad)

    def test_skill_gates(self):
        def check(bc=85, card=69, match=69, curl=76, skills=()):
            return gates(card_control=bc, card_low_pass=card, match_low_pass=match,
                         curl=curl, skills=skills)
        turn = 'ball-control.marseille'
        self.assertFalse(check()[turn])
        self.assertFalse(check(bc=84, skills=['marseille-turn'])[turn])
        self.assertTrue(check(skills=['marseille-turn'])[turn])
        outside = 'low-pass.outside'
        self.assertFalse(check(skills=['outside-curler'])[outside])
        self.assertTrue(check(card=70)[outside])
        self.assertTrue(check(match=70)[outside])
        for value in (75,76,80,81):
            self.assertEqual(check(curl=value)['curl.long'], value >= 81)
            self.assertEqual(check(curl=value, skills=['pinpoint-crossing'])['curl.long'],
                             value >= 76)

    def test_speed(self):
        self.assertAlmostEqual(ball_speed(1, 1), 30.7)
        self.assertAlmostEqual(ball_speed(.5, 1), ball_speed(1, .5))
        self.assertAlmostEqual(ball_speed(1, 1, special=True)-ball_speed(1, 1), 1.05)
        with self.assertRaises(ValueError):
            ball_speed(-1, 1)

    def test_boundary_types(self):
        rows = {m['id']:m for name in load('order') for m in load(name)['mechanisms']}
        for key, tag, values in [
            ('ball-control.recovery','discrete',[78,95,111]),
            ('dribbling.evasion','hard_threshold',[150]),
            ('tight-possession.cadence','benefit_breakpoint',[60,90]),
            ('offensive-awareness.run','benefit_cap',[97]),
            ('jumping.parry','hard_threshold',[85])]:
            self.assertEqual((rows[key]['type'], rows[key]['values']), (tag,values))


if __name__ == '__main__':
    unittest.main()
