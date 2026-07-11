def build_rules_from_coefficients(coeffs, callback):
    return {
        nutrient: lambda p, context, coeff=coeff: callback(p, context, coeff, nutrient)
        for nutrient, coeff in coeffs.items()
    }
