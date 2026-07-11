import math

from Constants import MG, MCG
from data_types import Params
from data_types.Range import Range
from data_types.enum.Movement import Movement
from data_types.enum.Nutrient import Nutrient
from data_types.enum.Sex import Sex
from tools.build_rules_from_coefficients import build_rules_from_coefficients

BASE_NEED = {
    Nutrient.IRON: Range(8.0, 18.0) * MG,
    Nutrient.ZINC: Range(8.0, 12.0) * MG,
    Nutrient.COPPER: Range(0.9, 10) * MG,
    Nutrient.SELENIUM: Range(55.0, 400) * MCG,
    Nutrient.IODINE: Range(150.0, 1100.0) * MCG,
}

MULTIPLIERS = {
    Nutrient.IRON: [
        lambda p:
        {
            Sex.MALE: 1,
            Sex.FEMALE: (2.25, 1.1),
            Sex.PREGNANT: (3.375, 2),
        }[Params.sex(p)],

        lambda p: (1.1, 1) if Params.movement(p) != Movement.LOW else 1
    ],
    Nutrient.ZINC: [
        lambda p:
        {
            Movement.LOW: 1,
            Movement.LIGHT: 1,
            Movement.MEDIUM: (1.05, 1.1),
            Movement.INTENSE: (1.1, 1.15)
        }[Params.movement(p)]
    ],
    Nutrient.IODINE: [
        lambda p:
        (1.45, 1) if Params.sex(p) == Sex.PREGNANT else 1,
    ],
}


def build_rules_for_trace_minerals():
    return build_rules_from_coefficients(
        BASE_NEED,
        lambda p, context, base, nutrient:
        base * math.prod(multiplier(p) for multiplier in MULTIPLIERS.get(nutrient, []))
    )
