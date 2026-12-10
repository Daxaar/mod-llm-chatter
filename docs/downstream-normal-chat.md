# Downstream normal-chat refinements

This fork tracks Hokken/mod-llm-chatter upstream master. Keep the downstream changes reviewable against that base and merge upstream before deploying a new paired server/bridge release.

- Suppress narrow office-style generated dialogue at the message insertion boundary, before ordinary party slot reservation. This is a downstream immersion guard, not a replacement for semantic prompt context.
- Normal-mode player-driven guild replies retain player history, but include generated dialogue only when explicitly quoted. Summarized history and random callbacks remain available in roleplay mode.
- Normal party/guild guidance emphasizes concise, relevant gameplay chatter, verified character facts and avoiding invented abilities or professions. Roleplay guidance is unchanged.

Tests: `python -m pytest tools/tests/test_daxaar_normal_chat.py`. Complete upstream suite should also be compared with an unmodified upstream checkout. The current snapshot includes upstream party delivery and heard-history changes; deploy the matching C++ module and Python bridge together, after a compatible core build and configuration review. No database migration is introduced by this downstream patch.
