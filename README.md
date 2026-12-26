# Eight Arms, One Ramen Pot

[![make.fun bounty](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![rank](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/ciqqqs-stack/makefun-dec26-eight-arms-ramen/rank.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)
[![reward](https://make.fun/badge/u-bryanphan-eight-arms-one-ramen-pot-918097a0/ciqqqs-stack/makefun-dec26-eight-arms-ramen/reward.svg)](https://make.fun/bounty/u-bryanphan-eight-arms-one-ramen-pot-918097a0)

A square 1024×1024 illustration of a focused octopus chef in a white
headband running a busy ramen kitchen single-handedly — all eight arms at
once: stirring the big stock pot, lifting noodles high with chopsticks,
torching chashu, sprinkling green onions, wiping away sweat, and sliding a
steaming finished bowl across the bustling counter. Warm lantern light,
curling steam, and finished bowls with egg, nori, and chashu in the
foreground. Family-friendly, no text.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

`main.py` (standard library only) validates that the bundled `entry.png`
is a 1024×1024 PNG via its header (specific errors for a truncated file,
bad signature, malformed IHDR, or an oversized/empty file), copies it to
`$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`), and verifies the
copy is complete and still parses as 1024×1024 before reporting success.

## Test

```sh
python3 -m unittest test_entry -v
```

## License

MIT — see [LICENSE](LICENSE).
