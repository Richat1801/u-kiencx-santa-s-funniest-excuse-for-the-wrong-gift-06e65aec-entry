# Santa's Funniest Excuse for the Wrong Gift

[![make.fun competition](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec.svg)](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![rank](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/Richat1801/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec-entry/rank.svg)](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)
[![reward](https://make.fun/badge/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec/Richat1801/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec-entry/reward.svg)](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec)

An entry for the [make.fun competition "Santa's Funniest Excuse for the
Wrong Gift"](https://make.fun/c/u-kiencx-santa-s-funniest-excuse-for-the-wrong-gift-06e65aec):
one funny English line, Santa's excuse for delivering the wrong gift,
judged pairwise against the other entries.

## How it works

`main.py` (Python 3.13, standard library only, no network) holds a bank
of ten candidate excuses, each scored in the comments against the judge's
published criteria: a real excuse, a laugh with a twist in the last few
words, instant comprehension, Santa's cheerful and flustered voice, and
clean wording. It deterministically picks the highest weighted score
inside the 1-200 character gate and writes that one line to
`/output/entry.txt`.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

For a local test without touching `/output`, set `MAKEFUN_OUTPUT` to a
path of your choice.

## License

MIT — see [LICENSE](LICENSE).
