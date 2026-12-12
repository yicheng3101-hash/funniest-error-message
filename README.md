# Funniest Error Message for Real Life Wins

[![make.fun · u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/yicheng3101-hash/funniest-error-message/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/yicheng3101-hash/funniest-error-message/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

A make.fun bounty entry: the funniest single-sentence error message
about an everyday human problem, realistic error code included.

> Error ERR_SNOOZE_LOOP: You have snoozed seven times; the morning has been rescheduled without you.

The code names the exact failure mode instead of decorating a pun:
seven snoozes is the concrete detail, and the twist is that the
morning did not wait around to be woken up for - it was rescheduled
without you. One sentence, 14 words, punch word last.

## Running

```sh
python3 main.py
```

This writes the entry text to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
when that variable is set, otherwise to `/output/entry.txt`, per the
kit contract. Standard library only, deterministic, no network.

## License

MIT - see [LICENSE](LICENSE).
