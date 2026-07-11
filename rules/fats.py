from data_types.Range import Range
from data_types.enum.Nutrient import Nutrient
from tools.build_rules_from_coefficients import build_rules_from_coefficients

FATS_COEFFICIENTS = {
    Nutrient.FAT_SATURATED: Range(0, 0.1),
    Nutrient.FAT_MONOUNSATURATED: Range(0.3, None),
    Nutrient.FAT_POLYUNSATURATED: Range(0.1, None),
}


def build_rules_for_fats():
    build_rules_from_coefficients(
        FATS_COEFFICIENTS,
        lambda p, context, coeff: context[Nutrient.FAT] * coeff
    )
