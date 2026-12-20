#!/usr/bin/env python3
"""서울 성동구·영등포구 날씨/미세먼지를 Open-Meteo(API 키 불필요)에서 가져와 weather.txt에 이어 붙임."""
import json
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

OUT = Path.home() / "claude-workspace" / "weather.txt"
PLACES = {"성동구": (37.5634, 127.0369), "영등포구": (37.5264, 126.8962)}

WMO = {0: "맑음", 1: "대체로 맑음", 2: "구름 조금", 3: "흐림", 45: "안개", 48: "안개",
       51: "약한 이슬비", 53: "이슬비", 55: "강한 이슬비", 61: "약한 비", 63: "비", 65: "강한 비",
       66: "어는 비", 67: "어는 비", 71: "약한 눈", 73: "눈", 75: "강한 눈", 77: "싸락눈",
       80: "소나기", 81: "소나기", 82: "강한 소나기", 85: "눈 소나기", 86: "강한 눈 소나기",
       95: "뇌우", 96: "뇌우(우박)", 99: "뇌우(우박)"}


def get(url, params):
    full = url + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(full, timeout=20) as r:
        return json.load(r)


def grade(v, cuts):  # 환경부 기준
    if v is None:
        return "정보없음"
    for cut, name in zip(cuts, ("좋음", "보통", "나쁨")):
        if v <= cut:
            return name
    return "매우나쁨"


def report(name, lat, lon):
    base = {"latitude": lat, "longitude": lon, "timezone": "Asia/Seoul"}
    w = get("https://api.open-meteo.com/v1/forecast", {**base,
            "current": "temperature_2m,apparent_temperature,weather_code,relative_humidity_2m",
            "daily": "temperature_2m_min,temperature_2m_max,precipitation_probability_max",
            "forecast_days": 1})
    a = get("https://air-quality-api.open-meteo.com/v1/air-quality", {**base, "current": "pm10,pm2_5"})
    c, d, ac = w["current"], w["daily"], a["current"]
    pm10, pm25 = ac.get("pm10"), ac.get("pm2_5")
    return (f"[{name}]\n"
            f"  날씨: {WMO.get(c['weather_code'], '코드 ' + str(c['weather_code']))}\n"
            f"  현재 {c['temperature_2m']}°C (체감 {c['apparent_temperature']}°C), 습도 {c['relative_humidity_2m']}%\n"
            f"  오늘 최저 {d['temperature_2m_min'][0]}°C / 최고 {d['temperature_2m_max'][0]}°C, "
            f"강수확률 {d['precipitation_probability_max'][0]}%\n"
            f"  미세먼지 PM10 {pm10}㎍/㎥ ({grade(pm10, (30, 80, 150))}), "
            f"초미세먼지 PM2.5 {pm25}㎍/㎥ ({grade(pm25, (15, 35, 75))})\n")


def main():
    lines = [f"===== {datetime.now():%Y-%m-%d %H:%M} ====="]
    for name, (lat, lon) in PLACES.items():
        try:
            lines.append(report(name, lat, lon))
        except Exception as e:  # 한 지역 실패해도 나머지는 기록
            lines.append(f"[{name}] 가져오기 실패: {e}\n")
    lines.append("※ 출처: Open-Meteo (미세먼지는 모델 추정값)\n")
    with OUT.open("a", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
