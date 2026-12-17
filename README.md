[![make.fun · u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![rank](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/Ezreal23/sleepy-owl-barista/rank.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)
[![reward](https://make.fun/badge/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db/Ezreal23/sleepy-owl-barista/reward.svg)](https://make.fun/bounty/u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-brewed-to-perfection-a-sleepy-owl-ce6116db)

# Sleepy Owl Barista

One picture for the make.fun bounty "Brewed to Perfection: A Sleepy Owl
Barista's First Latte Art": a tiny, sleepy owl barista in a cozy morning
cafe apron, one eye half-shut and feathers ruffled, tongue tip out in
concentration, carefully pouring steamed milk into a big ceramic mug —
to reveal a hilariously crooked, lopsided foam heart.

![Sleepy owl barista pouring a crooked-heart latte](owl.jpg)

## Run

```sh
python3 main.py
```

Writes the 1024x1024 image to `/output/entry.png` (set
`MAKEFUN_OUTPUT_DIR` to write elsewhere). Standard library only, no
network, deterministic: every run writes byte-identical output. The
program verifies the shipped JPEG is whole, exactly 1024x1024, and
under the 1 MiB gate cap before copying it out.

## License

MIT — see [LICENSE](LICENSE).
