"""Check slot constraints and selected reported thresholds, without ranking."""
import json
from pathlib import Path


def check_slots(*, native, kept, additions, eligible):
    """Inputs are canonical skill IDs. Eligibility comes from the caller."""
    extra = [*kept, *additions]
    if len(extra) > 5:
        raise ValueError('More than five additional skills')
    if len(set(extra)) != len(extra) or set(native).intersection(extra):
        raise ValueError('Duplicate skill')
    if set(additions).difference(eligible):
        raise ValueError('New skill not on eligible list')
    return 5 - len(extra)


def mechanism(key):
    path = Path(__file__).resolve().parents[1] / 'data' / (key.split('.')[0]+'.json')
    rows = json.loads(path.read_text(encoding='utf8'))['mechanisms']
    return next(m for m in rows if m['id'] == key)


def gates(*, card_control, card_low_pass, match_low_pass, curl, skills):
    """Return attribute/skill gates only. No in-match activation prediction."""
    turn = mechanism('ball-control.marseille')
    outside = mechanism('low-pass.outside')
    bend = mechanism('curl.long')
    required = bend['values'][0]
    if 'pinpoint-crossing' in skills:
        required = bend['with_skill']['pinpoint-crossing']
    return {
        turn['id']: 'marseille-turn' in skills and card_control >= turn['values'][0],
        outside['id']: max(card_low_pass, match_low_pass) >= outside['values'][0],
        bend['id']: curl >= required,
    }
