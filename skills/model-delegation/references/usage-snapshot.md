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

Try in this order and stop at the first that returns the file:

```bash
cat ~/UsageMonitor/usage-snapshot.json          # 1. a shell or file-read tool on the Mac itself (Desktop Commander, a local terminal)
cat ~/mnt/UsageMonitor/usage-snapshot.json      # 2. the device shell's mount, when ~/UsageMonitor is a connected folder
# 3. folder not connected: request access to ~/UsageMonitor once, then retry 2
```

Shape:

```json
{
  "fetched_at": "2026-12-17T23:11:00+00:00",
  "quotas": {
    "five_hour": {"pct": 11, "resets_at": "..."},
    "seven_day": {"pct": 19, "resets_at": "..."},
    "seven_day_fable": {"pct": 30, "resets_at": "..."}
  },
  "line": "5h 11% · 7d 19% · 7d fable 30%"
}
```

`seven_day_fable` is the weekly Fable allowance. Report it whenever the file has it; if the
key is absent, leave that figure out and say nothing about it.

## How to report

`usage: 5h 11%→14% · 7d 19%→20% · 7d fable 30%→31% (as of 17:32)` — from
`quotas.five_hour.pct`, `quotas.seven_day.pct` and `quotas.seven_day_fable.pct`, with the
after-reading's `fetched_at` in the user's local time.

- Whole percents only. A small task reads `19%→19%`: report it as is, never estimate a fraction.
- After-reading `fetched_at` older than 10 minutes, or equal to the before-reading's: append `stale`.
- Unreadable (no tool reaches the Mac, Mac offline, file missing, bad JSON): write
  `usage: n/a (snapshot unreadable: <reason>)`, with the reason from a read attempted in
  this task. A skipped read is not unreadable. Never fill the field from memory or estimate.
- Before-reading missed: take the after-reading and report `<after> (no before-reading)`.
- A 5-hour window that reset between the two reads can read lower afterwards: report it as is.
- Readings are account-wide: other sessions running at the same time count toward the change.
