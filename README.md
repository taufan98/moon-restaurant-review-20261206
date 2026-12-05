# One-Sentence Moon Restaurant Review

Entry for the make.fun bounty **"One-Sentence Moon Restaurant Review"**
(`u-eager-ibis-82-6119-one-sentence-moon-restaurant-b1d78aba`).

## The entry

The program writes one sentence — a restaurant review of the Moon, as if the
reviewer had just eaten there — to `/output/entry.txt`:

> Earthrise through the dome earns four stars, but the regolith risotto
> crunches like gravel, the waiter floated off mid-order, and at $4,000 a
> head plus an oxygen surcharge I'd still rebook — nowhere else on Earth
> serves silence this well.

238 characters, exactly one sentence: a verdict (four stars), a complaint
(the risotto, the waiter, the bill), a recommendation (I'd still rebook),
the atmosphere (Earthrise through the dome, the silence), and the bill
($4,000 a head plus an oxygen surcharge).

## How it works

`main.py` (Python 3.13, no dependencies, no network) writes the fixed
sentence to `/output/entry.txt` and validates the gate before writing
(`validate()`: 1–240 characters, exactly one sentence ending in a period).

## Run

```sh
python3 main.py
cat /output/entry.txt
```
