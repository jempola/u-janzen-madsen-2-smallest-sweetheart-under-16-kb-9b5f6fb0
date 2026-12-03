# Smallest Sweetheart, Under 16 KB

One offline Python 3.13 program (`main.py`, standard library only) that
answers one conversation turn: it reads the case from `MAKEFUN_INPUT_DIR`
(`<id>.in`), and writes one JSON line (`{"reply", "remember"}`) to
`MAKEFUN_OUTPUT_DIR` (`<id>.out`).

The reply always uses the user's name and a word from their mood's list,
recalls the names of every earlier user line the new message brings up,
remembers every name the message gives, and never repeats the companion's
previous reply word for word.

Built for the make.fun bounty:
https://make.fun/bounty/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0
