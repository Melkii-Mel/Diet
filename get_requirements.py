from data_types.Requirements import Requirements
from data_types.enum.AminoAcid import AminoAcid
from data_types.enum.Goal import Goal


def get_requirements(weight_kg: float, goal: Goal, activity=1.4):
    base_kcal = 22 * weight_kg * activity

    if goal == Goal.CUT:
        kcal_min, kcal_max = base_kcal * 0.80, base_kcal * 0.90
        protein = 2.2 * weight_kg

    elif goal == Goal.RECOMPOSITION:
        kcal_min, kcal_max = base_kcal * 0.95, base_kcal * 1.05
        protein = 2.0 * weight_kg

    elif goal == Goal.BULK:
        kcal_min, kcal_max = base_kcal * 1.10, base_kcal * 1.20
        protein = 1.8 * weight_kg

    else:
        kcal_min, kcal_max = base_kcal * 0.98, base_kcal * 1.02
        protein = 1.6 * weight_kg

    amino = {
        AminoAcid.LYSINE: 0.045 * protein,
        AminoAcid.METHIONINE_CYSTINE: 0.022 * protein,
        AminoAcid.THREONINE: 0.023 * protein,
        AminoAcid.TRYPTOPHAN: 0.006 * protein,
        AminoAcid.LEUCINE: 0.059 * protein,
    }

    return Requirements(
        kcal_min=kcal_min,
        kcal_max=kcal_max,
        protein=protein,
        fat=0.8 * weight_kg,
        amino_acids=amino
    )
