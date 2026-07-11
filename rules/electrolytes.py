from types import Params
from data_types.Range import Range
from data_types.enum.Movement import Movement
from data_types.enum.Nutrient import Nutrient
from data_types.enum.Sweating import Sweating
from tools.build_rules_from_coefficients import build_rules_from_coefficients

BASE_NEED_MG = {
    Nutrient.CALCIUM: Range(1000, 1200),
    Nutrient.PHOSPHORUS: Range(700, 1200),
    Nutrient.MAGNESIUM: Range(300, 420),
    Nutrient.SODIUM: Range(1500, 2300),
    Nutrient.POTASSIUM: Range(2600, 3400),
    Nutrient.CHLORIDE: Range(2000, 3000),
}

UPPER_LIMIT = {
    Nutrient.CALCIUM: 2.5,
    Nutrient.PHOSPHORUS: 4,
    Nutrient.MAGNESIUM: None,
    Nutrient.SODIUM: 3,
    Nutrient.POTASSIUM: None,
    Nutrient.CHLORIDE: 3.6,
}

ACTIVITY_FACTOR = {
    Movement.LOW: 0.0,
    Movement.LIGHT: 0.04,
    Movement.MEDIUM: 0.08,
    Movement.INTENSE: 0.16,
}

SWEATING_FACTOR = {
    Sweating.LOW: 0.0,
    Sweating.MEDIUM: 0.08,
    Sweating.HIGH: 0.18,
    Sweating.EXTREME: 0.3,
}

ACTIVITY_IMPACT = {
    Nutrient.CALCIUM: 0.05,
    Nutrient.PHOSPHORUS: 0.0,
    Nutrient.MAGNESIUM: 0.08,
    Nutrient.SODIUM: 0.15,
    Nutrient.POTASSIUM: 0.1,
    Nutrient.CHLORIDE: 0.15,
}

SWEATING_IMPACT = {
    Nutrient.CALCIUM: 0.0,
    Nutrient.PHOSPHORUS: 0.0,
    Nutrient.MAGNESIUM: 0.15,
    Nutrient.SODIUM: 0.9,
    Nutrient.POTASSIUM: 0.25,
    Nutrient.CHLORIDE: 0.8,
}

WEIGHT_REF = 70.0


def build_rules_for_electrolytes():
    return build_rules_from_coefficients(
        BASE_NEED_MG,
        lambda p, context, base, nutrient:
        limit(
            base / 1000
            * (Params.weight(p) / WEIGHT_REF) ** 0.75
            * (1 + ACTIVITY_FACTOR[Params.movement(p)] * ACTIVITY_IMPACT[nutrient]
               + SWEATING_FACTOR[Params.sweating(p)] * SWEATING_IMPACT[nutrient]),
            UPPER_LIMIT[nutrient]
        )
    )


def limit(base_range: Range, cap: float) -> Range:
    return base_range * min(cap, base_range.max) / base_range.max
