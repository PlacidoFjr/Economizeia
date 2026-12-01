import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.services.financial_period import period_bounds, period_month, period_count, period_dates


class FinancialPeriodTests(unittest.TestCase):
    def test_calendar_change_does_not_change_salary_period(self):
        self.assertEqual(period_month(date(2026, 12, 1), 24), "2026-11")
        self.assertEqual(period_month(date(2026, 12, 23), 24), "2026-11")
        self.assertEqual(period_month(date(2026, 12, 24), 24), "2026-12")
        self.assertEqual(period_bounds("2026-11", 24), (date(2026, 11, 24), date(2026, 12, 23)))

    def test_last_day_short_month_and_leap_year(self):
        self.assertEqual(period_bounds("2027-01", 31), (date(2027, 1, 31), date(2027, 2, 27)))
        self.assertEqual(period_month(date(2027, 2, 28), 31), "2027-02")
        self.assertEqual(period_bounds("2028-02", 31), (date(2028, 2, 29), date(2028, 3, 30)))

    def test_dated_commitments_and_undated_budgets(self):
        item = dict(kind="expense", frequency="monthly", month="2026-11", day="2026-11-05")
        self.assertEqual(period_count(item, "2026-11", 24), 1)
        self.assertEqual(period_dates(item, "2026-11", 24), [date(2026, 12, 5)])
        item.update(frequency="once", month="2026-12", day="2026-12-05")
        self.assertEqual(period_count(item, "2026-11", 24), 1)
        self.assertEqual(period_count(item, "2026-12", 24), 0)
        item.update(day=None)
        self.assertEqual(period_count(item, "2026-11", 24), 0)
        self.assertEqual(period_count(item, "2026-12", 24), 1)
