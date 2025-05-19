Break Down Chat Instagram JSON Exports into Graph and CSV

Example usage:

| Command‑line part | Example value              | Purpose / Notes                                |
|-------------------|----------------------------|------------------------------------------------|
| `python counter.py` | —                        | Run the script                                 |
| *positional*       | `path/to/message_1.json`  | Instagram chat JSON input                      |
| `-c`, `--csv`      | `stats.csv`               | Export counts to CSV (optional)                |
| `-p`, `--plot`     | `stats_weekly.png`        | Save weekly plot as PNG (optional)             |
| `-t`, `--tz`       | `America/New_York`        | Set timezone (optional, default **Europe/Madrid**) |


python counter.py \
       path/to/message_1.json \
       -c stats.csv \
       -p stats_weekly.png \
       -t America/New_York
