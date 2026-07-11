import math

from Constants import MCG, MG
from data_types import Params
from data_types.Params import pregnant_and_lactating
from data_types.Range import Range
from data_types.enum.Nutrient import Nutrient
from data_types.enum.Sex import Sex
from tools.build_rules_from_coefficients import build_rules_from_coefficients

BASE_VITAMIN_REQUIREMENTS = {
    Nutrient.VITAMIN_A: Range(900, 3000) * MCG,  # RAE
    Nutrient.VITAMIN_D: Range(30, 100) * MCG,
    Nutrient.VITAMIN_E: Range(15, 1000) * MG,
    Nutrient.VITAMIN_C: Range(90, 2000) * MG,

    Nutrient.B1: Range(1.2, None) * MG,
    Nutrient.B2: Range(1.3, None) * MG,
    Nutrient.B3: Range(16, 35) * MG,
    Nutrient.B5: Range(5, None) * MG,
    Nutrient.B6: Range(1.7, 100) * MG,

    Nutrient.B7: Range(30, None) * MCG,
    Nutrient.B9: Range(400, 1000) * MCG,  # DFE
    Nutrient.B12: Range(2.4, None) * MCG,
}

MULTIPLIERS = {
    Nutrient.VITAMIN_A: [
        lambda p:
        (1.45, 1) if Params.lactating(p) else
        (0.86, 1) if Params.sex(p) == Sex.PREGNANT else 1
    ],
    Nutrient.VITAMIN_C: [
        lambda p: (1.35, 1) if Params.smoking(p) else 1
    ],
    Nutrient.B6: [
        lambda p: (1.15, 1) if Params.age(p) >= 50 else 1
    ],
    Nutrient.B9: [
        lambda p: (1.75, 1) if pregnant_and_lactating(p) else (
            (1.5, 1) if Params.sex(p) == Sex.PREGNANT else (
                (1.25, 1) if Params.lactating(p) else 1
            )
        )
    ],
}


def build_rules_for_vitamins():
    return build_rules_from_coefficients(
        BASE_VITAMIN_REQUIREMENTS,
        lambda p, context, base, nutrient:
        base * math.prod(multiplier(p) for multiplier in MULTIPLIERS.get(nutrient, []))
    )
