from types import Params
from data_types.Range import Range
from data_types.enum.Goal import Goal


def kcal(params) -> Range:
    base = 22 * Params.weight(params) * Params.pal(params)
    return base * {
        Goal.CUT: Range(0.80, 0.90),
        Goal.RECOMPOSITION: Range(0.95, 1.05),
        Goal.BULK: Range(1.10, 1.20),
        Goal.MAINTAIN: Range(0.98, 1.02),
    }[Params.goal(params)]
