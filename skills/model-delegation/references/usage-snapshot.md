# Usage snapshot — filling the signature's `usage:` field

Source: the opt-in `usage_snapshot_path` setting of the Usage Monitor for Claude menu bar
app ([amanuelmamo7/usage-monitor-for-claude-mac](https://github.com/amanuelmamo7/usage-monitor-for-claude-mac)).
The app rewrites a JSON file of whole-percent readings after every successful poll
(every 2–3 minutes). The file never holds the token or account details.

## When to read

1. **Before:** right after the triage line, before the first work call.
2. **After:** right before writing the signature.

The two reads do not count toward the in-session ceiling.

## How to read

```bash
# device shell on the user's Mac; the snapshot's folder must be connected to the session
cat ~/mnt/UsageMonitor/usage-snapshot.json      # Cowork device shell mount
cat ~/UsageMonitor/usage-snapshot.json          # a local shell on the Mac
```

Shape:

```json
{
  "fetched_at": "2026-12-17T23:11:00+00:00",
  "quotas": {
    "five_hour": {"pct": 11, "resets_at": "..."},
    "seven_day": {"pct": 19, "resets_at": "..."}
  },
  "line": "5h 11% · 7d 19%"
}
```

## How to report

`usage: 7d 19%→20% · 5h 11%→14% (as of 17:32)` — from `quotas.seven_day.pct` and
`quotas.five_hour.pct`, with the after-reading's `fetched_at` in the user's local time.

- Whole percents only. A small task reads `19%→19%`: report it as is, never estimate a fraction.
- After-reading `fetched_at` older than 10 minutes, or equal to the before-reading's: append `stale`.
- Unreadable (no device shell, folder not connected, file missing, bad JSON): write
  `usage: n/a (snapshot unreadable: <reason>)`. Never fill the field from memory or estimate.
- Readings are account-wide: other sessions running at the same time count toward the change.
