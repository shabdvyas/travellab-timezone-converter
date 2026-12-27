"""Timezone Converter - DST-aware conversions with zoneinfo."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

ZONES={"Delhi":"Asia/Kolkata","London":"Europe/London","New York":"America/New_York",
       "Tokyo":"Asia/Tokyo","Sydney":"Australia/Sydney","Dubai":"Asia/Dubai","Paris":"Europe/Paris"}

def convert(dt, from_city, to_city):
    if dt.tzinfo is None: dt=dt.replace(tzinfo=ZoneInfo(ZONES[from_city]))
    return dt.astimezone(ZoneInfo(ZONES[to_city]))

def offset_hours(city, dt):
    aware=dt.replace(tzinfo=ZoneInfo(ZONES[city])) if dt.tzinfo is None else dt.astimezone(ZoneInfo(ZONES[city]))
    return aware.utcoffset().total_seconds()/3600

def world_clock(dt, base="Delhi"):
    return {c: convert(dt,base,c) for c in ZONES}

def main():
    departure=datetime(2026,12,26,9,30)
    print("Timezone Converter Demo")
    print(f"Base: Delhi {departure:%Y-%m-%d %H:%M} IST")
    for city,t in world_clock(departure).items():
        print(f"  {city:<10} {t:%Y-%m-%d %H:%M %Z}  (UTC{offset_hours(city,departure):+.1f})")
    arrival=convert(datetime(2026,12,26,14,0),"London","Delhi")
    print(f"London 14:00 -> Delhi {arrival:%Y-%m-%d %H:%M %Z}")

if __name__=="__main__": main()
