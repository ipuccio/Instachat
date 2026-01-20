# Instachat

A Python tool for analyzing Instagram chat exports. Instachat processes Instagram JSON chat files and generates statistics including daily, monthly, and weekly message counts, with optional CSV export and visual graphs.

## Features

- 📊 Count messages by day, month, and week
- 📈 Generate weekly message trend plots
- 📄 Export statistics to CSV
- 🌍 Timezone support (IANA names or UTC offsets)
- 🔍 Comprehensive chat analysis from Instagram JSON exports

## Prerequisites

- Python 3.7 or higher
- Instagram chat export JSON file (downloaded from Instagram)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/ipuccio/Instachat.git
   cd Instachat
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

Analyze a chat file and print statistics to console:

```bash
python counter.py path/to/message_1.json
```

### Full Example

Generate all outputs with custom timezone:

```bash
python counter.py path/to/message_1.json \
    -c stats.csv \
    -p stats_weekly.png \
    -t America/New_York
```

### Command-Line Options

| Option | Long Form | Argument | Description |
|--------|-----------|----------|-------------|
| (required) | — | `<json_file>` | Path to Instagram chat JSON file |
| `-c` | `--csv` | `<filename>` | Export daily and monthly counts to CSV file |
| `-p` | `--plot` | `<filename>` | Save weekly message trend plot as PNG |
| `-t` | `--tz` | `<timezone>` | Timezone for date conversion (default: `Europe/Madrid`)<br>Examples: `America/New_York`, `Asia/Tokyo`, `+02:00` |

## Output

The script outputs:
- **Console**: Daily and monthly message counts, plus total message count
- **CSV file** (optional): Structured data with daily counts, monthly counts, and totals
- **PNG plot** (optional): Line graph showing weekly message trends over time
