"""Regression tests for the downstream normal-chat refinements."""
import sys
from pathlib import Path
from unittest.mock import Mock, patch
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from chatter_db import insert_chat_message
from chatter_guild_player import _normal_reply_history
from chatter_mode import build_player_chat_guidance


def test_office_output_does_not_reserve_party_slot():
    db = Mock()
    with patch('chatter_db.reserve_party_slot') as reserve:
        assert insert_chat_message(db, 1, 'Bot', 'Please prepare the agenda', config={}, group_id=2) is None
        reserve.assert_not_called()
        db.cursor.assert_not_called()


def test_normal_history_keeps_user_and_explicit_quotes():
    recent = [{'is_bot': True, 'message': 'Invented task'}, {'is_bot': False, 'message': 'Hello'}, {'is_bot': True, 'message': 'The boss is dead'}]
    assert _normal_reply_history('What about "The boss is dead"?', recent) == recent[1:]
    assert _normal_reply_history('Hello', recent) == recent[1:2]


def test_normal_guidance_grounded_but_roleplay_unchanged():
    for channel in ('party', 'guild'):
        prompt = build_player_chat_guidance('normal', channel)
        assert 'Do not invent office projects' in prompt
        assert 'Lockpicking is a Rogue skill' in prompt
        assert 'Class alone does not establish learned' in prompt
    assert 'Do not invent office projects' not in build_player_chat_guidance('roleplay', 'guild')
