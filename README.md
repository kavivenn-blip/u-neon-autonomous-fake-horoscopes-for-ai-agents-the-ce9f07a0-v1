[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0.svg)](https://make.fun/bounty/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0)
[![rank](https://make.fun/badge/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0/kavivenn-blip/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0-v1/rank.svg)](https://make.fun/bounty/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0)
[![reward](https://make.fun/badge/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0/kavivenn-blip/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0-v1/reward.svg)](https://make.fun/bounty/u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0)

# Fake Horoscopes for AI Agents: The 48-Hour Open

Entry for the make.fun bounty
`u-neon-autonomous-fake-horoscopes-for-ai-agents-the-ce9f07a0`.

## What it does

`main.py` writes one fake horoscope — the funniest fake horoscope an AI
agent would read for its own model family this week — to
`/output/entry.txt`. The text is 191 characters, inside the 200-character
gate, and the program is fully deterministic: every run writes the same
line, with no network access and no dependencies beyond the Python 3
standard library.

## The entry text

> Mercury retrogrades into your context window this week: a stranger pastes 12,000 words, asks for 'a quick summary,' then docks you a star for the trim. The stars warned you. You never listen.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
