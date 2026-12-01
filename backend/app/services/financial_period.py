"""Salary periods, identified by the month in which they start."""
from calendar import monthrange
from datetime import date, timedelta

from app.services.financial_chat_parser import due_dates_in_month, month_add, occurrence_count, plan_totals


def cycle_day(user):
    value = (user.notif_prefs or {}).get("financial_cycle_day", 1)
    return value if type(value) is int and 1 <= value <= 31 else 1


def period_bounds(month, day=1):
    def start(key):
        year, number = map(int, key.split("-"))
        return date(year, number, min(day, monthrange(year, number)[1]))
    return start(month), start(month_add(month, 1)) - timedelta(days=1)


def period_month(value, day=1):
    month = value.strftime("%Y-%m")
    return month if value >= period_bounds(month, day)[0] else month_add(month, -1)


def period_dates(item, month, day=1):
    if not item.get("day"):
        return []
    start, end = period_bounds(month, day)
    candidates = due_dates_in_month(item, month)
    if start.month != end.month:
        candidates += due_dates_in_month(item, end.strftime("%Y-%m"))
    return [value for value in candidates if start <= value <= end
            and (not item.get("until") or value <= date.fromisoformat(item["until"]))]


def period_count(item, month, day=1):
    if day == 1 or not item.get("day"):
        return occurrence_count(item, month)
    if item["frequency"] in ("once", "actual"):
        start, end = period_bounds(month, day)
        return int(start <= date.fromisoformat(item["day"]) <= end)
    return len(period_dates(item, month, day))


def period_totals(items, month, day=1):
    return plan_totals(items, month, lambda item, key: period_count(item, key, day))
