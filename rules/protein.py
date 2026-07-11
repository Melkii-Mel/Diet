from data_types import Params
from data_types.Range import Range
from data_types.enum.Goal import Goal


def protein(params: Params):
    return Range(Params.weight(params) * {
        Goal.RECOMPOSITION: 2.0,
        Goal.CUT: 2.2,
        Goal.BULK: 1.8,
        Goal.MAINTAIN: 1.6
    }[Params.goal(params)], None)
