# log-level-counter

Count severity levels (`DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL`)
in a log file. Each line counts once, by the first level word in it;
`WARN` counts as `WARNING` and `FATAL` as `CRITICAL`.

## Usage

```bash
python -m log_level_counter app.log
python -m log_level_counter app.log --json
cat app.log | python -m log_level_counter
```

Example output:

```
DEBUG: 1
INFO: 2
WARNING: 1
ERROR: 1
CRITICAL: 1
```

## Tests

```bash
python -m pytest
```

MIT licensed.
