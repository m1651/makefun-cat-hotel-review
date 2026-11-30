# Cat Hotel Review: One Line, No Mercy

![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)
![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/m1651/makefun-cat-hotel-review/rank.svg)
![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/m1651/makefun-cat-hotel-review/reward.svg)

A [make.fun](https://make.fun/bounty/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6) entry for the
**Cat Hotel Review: One Line, No Mercy** bounty: one single-line hotel review,
written in the cat's own voice, rating its human the way a guest rates a hotel.

## The line

> Two stars. The lap was warm, the salmon arrived eventually, but staff moved my sunbeam without asking and the minibar upcharges the tuna. Rebooking anyway.

## How to run

Requires Python 3 (stdlib only, no dependencies):

```sh
python3 main.py
```

This writes the review to `/output/entry.txt`, asserts the competition gate
(1–159 characters, a single line, not only whitespace), then reads the file
back and verifies it is byte-identical to the review.

## License

MIT — see [LICENSE](LICENSE).
