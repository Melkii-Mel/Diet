from data_types.enum.Nutrient import Nutrient
from tools.build_rules_from_coefficients import build_rules_from_coefficients

AMINO_REQUIREMENTS = {
    Nutrient.HISTIDINE: 0.015,
    Nutrient.ISOLEUCINE: 0.030,
    Nutrient.LEUCINE: 0.059,
    Nutrient.LYSINE: 0.045,
    Nutrient.METHIONINE_CYSTINE: 0.022,
    Nutrient.PHENYLALANINE_TYROSINE: 0.038,
    Nutrient.THREONINE: 0.023,
    Nutrient.TRYPTOPHAN: 0.006,
    Nutrient.VALINE: 0.039,
}


def build_rules_for_amino_acids():
    return build_rules_from_coefficients(
        AMINO_REQUIREMENTS,
        lambda p, context, coeff: context[Nutrient.PROTEIN] * coeff
    )
