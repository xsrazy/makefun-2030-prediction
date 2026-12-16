# makefun-2030-prediction

[![make.fun bounty](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![rank](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/xsrazy/makefun-2030-prediction/rank.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)
[![reward](https://make.fun/badge/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1/xsrazy/makefun-2030-prediction/reward.svg)](https://make.fun/bounty/u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-funniest-2030-prediction-in-one-line-52acb5b1)

An entry for the make.fun bounty "The Funniest 2030 Prediction in One Line": one funny, realistic, wholesome prediction about the world in 2030, in at most 160 characters.

## The line

> By 2030, hotels will advertise their most luxurious amenity: a light switch that simply turns on the light.

The joke is a reversal. Smart hotel rooms already hide a basic task behind apps, touch panels, voice assistants, and menus. By 2030 the trend runs so far that the premium feature is the ordinary one: a physical light switch that simply turns on the light. Yesterday's default becomes tomorrow's luxury, and that small, believable flip is the whole punch.

This line was the winner of a hybrid head-to-head: it came from GPT+ and beat the assistant's own candidates, because the light switch reversal is sharper and more specific than the more familiar robot and AI assistant tropes.

## Run

```sh
python3 main.py
```

By default the program writes `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The output is the line above plus a trailing newline: 107 characters, written with file mode 0644. The program validates the line before writing: UTF-8, 1 to 160 characters, a single line, and not only whitespace.

## License

MIT. See [LICENSE](LICENSE).
