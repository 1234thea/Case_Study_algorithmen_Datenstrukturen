from collections import defaultdict
from datetime import date, timedelta
from objects.maintenanance_class import MaintenancePlan


class MaintenanceService:
    @staticmethod
    def _next_on_or_after(first: date, interval_days: int, ref: date) -> date:
        if interval_days <= 0:
            raise ValueError("Das Wartungsintervall muss positiv sein.")
        if ref <= first:
            return first

        passed = (ref - first).days
        steps = (passed + interval_days - 1) // interval_days
        return first + timedelta(days=steps * interval_days)

    @classmethod
    def next_maintenance(cls) -> tuple[int, date] | None:
        today = date.today()
        best: tuple[int, date] | None = None

        for plan in MaintenancePlan.find_all():
            first = date.fromisoformat(plan.first_maintenance)
            due = cls._next_on_or_after(first, plan.interval_days, today)

            if best is None or due < best[1]:
                best = (plan.id, due)

        return best

    @classmethod
    def cost_per_quarter(cls) -> dict[tuple[int, int], float]:
        plans = MaintenancePlan.find_all()
        year = date.today().year
        start = date(year, 1, 1)
        end = date(year, 12, 31)
        costs = defaultdict(float)

        for plan in plans:
            first = date.fromisoformat(plan.first_maintenance)
            due = cls._next_on_or_after(first, plan.interval_days, start)
            while due <= end:
                quarter = (due.month - 1) // 3 + 1
                costs[(due.year, quarter)] += plan.cost
                due += timedelta(days=plan.interval_days)

        return dict(costs)
