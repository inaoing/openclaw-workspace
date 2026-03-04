#!/usr/bin/env python3
import argparse
import json
import urllib.parse
import urllib.request


def fetch_wttr(city: str):
    encoded = urllib.parse.quote(city)
    url = f"https://wttr.in/{encoded}?format=j1"
    req = urllib.request.Request(url, headers={"User-Agent": "openclaw-weather-skill/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def pick_desc(item: dict) -> str:
    desc = item.get("weatherDesc", [])
    if desc and isinstance(desc, list):
        return desc[0].get("value", "")
    return ""


def main():
    parser = argparse.ArgumentParser(description="Generate a concise morning weather digest from wttr.in")
    parser.add_argument("--city", required=True, help="City name, e.g. Beijing or Shanghai")
    args = parser.parse_args()

    data = fetch_wttr(args.city)

    curr = (data.get("current_condition") or [{}])[0]
    today = (data.get("weather") or [{}])[0]
    tomorrow = (data.get("weather") or [{}, {}])[1]

    curr_temp = curr.get("temp_C", "?")
    feels = curr.get("FeelsLikeC", "?")
    humidity = curr.get("humidity", "?")
    wind = curr.get("windspeedKmph", "?")
    curr_desc = pick_desc(curr) or "未知"

    t_min = today.get("mintempC", "?")
    t_max = today.get("maxtempC", "?")
    t_desc = pick_desc(today) or "未知"

    n_min = tomorrow.get("mintempC", "?")
    n_max = tomorrow.get("maxtempC", "?")
    n_desc = pick_desc(tomorrow) or "未知"

    print(f"📍{args.city} 早安天气")
    print(f"现在：{curr_desc}，{curr_temp}°C（体感 {feels}°C），湿度 {humidity}% ，风速 {wind} km/h")
    print(f"今天：{t_desc}，{t_min}~{t_max}°C")
    print(f"明天：{n_desc}，{n_min}~{n_max}°C")


if __name__ == "__main__":
    main()
