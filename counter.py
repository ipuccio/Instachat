# Example usage: python counter.py chat.json -c stats.csv -p weekly.png

import json
import sys
from datetime import datetime, timezone, timedelta
from collections import Counter
import csv
import matplotlib.pyplot as plt
from pathlib import Path

# CET timezone (UTC+1; daylight‑saving not handled deliberately)
CET = timezone(timedelta(hours=1))


def count_messages(json_path):
    """Return (daily Counter, monthly Counter, weekly Counter, total) for a given Instagram JSON export."""
    with open(json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    messages = data.get('messages', [])
    daily = Counter()
    monthly = Counter()
    weekly = Counter()  # ISO year‑week key YYYY‑WW

    for msg in messages:
        ts_ms = msg.get('timestamp_ms')
        if ts_ms is None:
            continue
        dt = datetime.fromtimestamp(ts_ms / 1000, tz=timezone.utc).astimezone(CET)
        day_key = dt.strftime('%Y-%m-%d')
        month_key = dt.strftime('%Y-%m')
        iso_year, iso_week, _ = dt.isocalendar()
        week_key = f"{iso_year}-{iso_week:02d}"
        daily[day_key] += 1
        monthly[month_key] += 1
        weekly[week_key] += 1

    total = sum(daily.values())

    # Fill missing days to keep timeline complete
    if daily:
        first_date = min(datetime.strptime(d, '%Y-%m-%d').date() for d in daily)
        last_date = max(datetime.strptime(d, '%Y-%m-%d').date() for d in daily)
        current = first_date
        while current <= last_date:
            key = current.strftime('%Y-%m-%d')
            daily.setdefault(key, 0)
            current += timedelta(days=1)

    return daily, monthly, weekly, total


def export_csv(daily, monthly, total, out_path):
    """Save results to CSV with three sections: daily, monthly, and overall total."""
    with open(out_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Messages"])
        for day in sorted(daily):
            writer.writerow([day, daily[day]])

        writer.writerow([])
        writer.writerow(["Month", "Messages"])
        for month in sorted(monthly):
            writer.writerow([month, monthly[month]])

        writer.writerow([])
        writer.writerow(["Total messages", total])


def plot_weekly(weekly_counter, out_path):
    """Plot week vs message count. Saves PNG to out_path."""
    weeks_sorted = sorted(weekly_counter)
    counts = [weekly_counter[w] for w in weeks_sorted]

    plt.figure()
    plt.plot(weeks_sorted, counts, marker='o')
    plt.xlabel('ISO Week (YYYY-WW)')
    plt.ylabel('Messages')
    plt.title('Messages per Week')
    plt.xticks(rotation=90, fontsize=8)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()


def main():
    import argparse

    parser = argparse.ArgumentParser(description='Count Instagram messages per day/month/week.')
    parser.add_argument('json_path', help='Path to chat JSON')
    parser.add_argument('-c', '--csv', help='Optional CSV output path')
    parser.add_argument('-p', '--plot', help='Optional PNG plot output path')

    args = parser.parse_args()

    daily, monthly, weekly, total = count_messages(args.json_path)

    # Print to console
    print("Daily counts:")
    for day in sorted(daily):
        print(f"{day}: {daily[day]}")
    print("\nMonthly counts:")
    for month in sorted(monthly):
        print(f"{month}: {monthly[month]}")
    print(f"\nTotal messages: {total}")

    if args.csv:
        export_csv(daily, monthly, total, args.csv)
        print(f"CSV saved to {args.csv}")

    if args.plot:
        plot_weekly(weekly, args.plot)
        print(f"Weekly plot saved to {args.plot}")


if __name__ == "__main__":
    main()
