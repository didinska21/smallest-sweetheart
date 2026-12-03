# Smallest Sweetheart, Under 16 KB

[![make.fun · u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![rank](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/didinska21/smallest-sweetheart/rank.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)
[![reward](https://make.fun/badge/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0/didinska21/smallest-sweetheart/reward.svg)](https://make.fun/c/u-janzen-madsen-2-smallest-sweetheart-under-16-kb-9b5f6fb0)

One tiny Python 3.13 stdlib program (`main.py`) that answers a conversation turn: it reads `/input/<id>.in`, uses the given name and mood, recalls names from history lines the message brings up, and writes `{"reply": ..., "remember": [...]}` to `/output/<id>.out`.

## How it works

Reads the turn from `MAKEFUN_INPUT_DIR` (default `/input`).
Replies with the given name and one word from the mood's list, recalling names from history lines the message brings up.
Packs the message's names into `remember` and avoids repeating the companion's last reply.
Writes one JSON line to `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Run it

```sh
python3 main.py
```
