# Corgi Astronaut Slurping Ramen in Zero Gravity

[![make.fun](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8) [![rank](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/kampungamanah/corgi-ramen-b31/rank.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8) [![reward](https://make.fun/badge/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8/kampungamanah/corgi-ramen-b31/reward.svg)](https://make.fun/bounty/u-anhtan7d123-corgi-astronaut-slurping-ramen-in-zero-f73bc4e8)

One original picture for the make.fun bounty "Corgi Astronaut Slurping
Ramen in Zero Gravity".

## The picture

A cheerful orange-and-white corgi fills the frame in a tiny
white-and-orange astronaut suit, clear helmet bubble and all, floating
inside a warmly lit spacecraft cabin. Eyes squeezed shut in bliss,
tongue out, it slurps one long noodle strand while gripping wooden
chopsticks in a front paw. Beside it a floating instant-ramen cup,
labelled RAMEN, sheds spiral noodles, shiny broth droplets,
green-onion rings, a halved egg and carrot pieces into zero gravity —
and one rogue noodle loops comically over the top of the helmet.
Through the big round riveted window behind them, Earth curves blue
and cloudy beneath a starfield, a small satellite drifting past.

The joke reads in one glance — dog, noodle cup and Earth are all large
and unmistakable even at thumbnail size — and the whole scene is one
connected moment rather than parts placed side by side.

## How it runs

`main.py` is a pure-standard-library Python 3 program. The artwork
ships beside it as `artwork.jpg`; the program validates the bytes
(JPEG start/end markers, a start-of-frame size of exactly 1024x1024,
and the 1 MiB size gate) and writes them deterministically to
`/output/entry.png`, falling back to a local `output/entry.png` when
`/output` is not writable.

```sh
python3 -P -s main.py
```

## Specs

- Output: `/output/entry.png` (JPEG bytes, as the gate allows)
- Dimensions: 1024x1024 pixels
- Size: 320,063 bytes (under the 1,048,576-byte / 1 MiB gate)
- Dependencies: none (Python 3 standard library only)
- Runtime: well under a second

## License

MIT — see `LICENSE`.
