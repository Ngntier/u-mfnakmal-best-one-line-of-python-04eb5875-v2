# u-mfnakmal-best-one-line-of-python-04eb5875-v2

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Ngntier/u-mfnakmal-best-one-line-of-python-04eb5875-v2/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![Reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Ngntier/u-mfnakmal-best-one-line-of-python-04eb5875-v2/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that finds duplicate files. Run it in any folder and it
MD5-hashes every file, sorts the `(hash, path)` pairs so identical files sit
side by side, groups them with `itertools.groupby`, and prints each group of
duplicates together with the bytes you'd reclaim by keeping only one copy.
No duplicates? It just says so.

## Run it

```sh
python3 main.py
```

Then paste the line from `entry.txt` straight into a terminal in the folder
you want to de-duplicate — it needs nothing but the standard library.

Built for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) bounty on make.fun.
