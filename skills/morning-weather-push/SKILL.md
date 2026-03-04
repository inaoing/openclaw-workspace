---
name: morning-weather-push
description: Generate and deliver a daily morning weather forecast message. Use when a user asks to set up recurring weather pushes (Telegram/Discord/other channels), customize city/time text, or maintain an automated morning weather briefing workflow.
---

# Morning Weather Push

Set up a reliable daily weather push with a clear message format and stable schedule.

## Quick Workflow

1. Confirm required inputs:
   - City (or district)
   - Push time (local timezone)
   - Delivery target (chat/channel)
   - Preferred language/tone
2. Generate weather text using `scripts/weather_digest.py`.
3. Send the message using the messaging tool in the current runtime.
4. Create a daily schedule (prefer cron-style scheduler for exact morning delivery).
5. Test once immediately, then keep the recurring job.

## Message Format

Keep the push short and actionable:

- Current condition + temperature + feels-like
- Today min/max + summary
- Tomorrow min/max + summary

Example:

- 📍Shanghai 早安天气
- 现在：多云，17°C（体感 16°C），湿度 62%，风速 9 km/h
- 今天：小雨，14~20°C
- 明天：多云，15~22°C

## Script

Use:

```bash
python3 scripts/weather_digest.py --city "Shanghai"
```

Notes:

- Data source: wttr.in JSON (`?format=j1`)
- If network is unstable, retry before failing the workflow.

## Scheduling Guidance

For exact “every morning” delivery, configure a daily scheduler entry at the user’s local time (for example 07:30). Avoid heartbeat for strict timing.

When scheduling, persist these parameters together:

- city
- timezone
- delivery target
- send time

## Maintenance

- Re-test after timezone changes or daylight saving transitions.
- If delivery fails, run one manual send first, then repair scheduler credentials/target.
