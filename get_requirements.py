from data.Requirements import Requirements
from data.enum.AminoAcid import AminoAcid
from data.enum.Goal import Goal


def get_requirements(weight_kg: float, goal: Goal, activity=1.4):
    base_kcal = 22 * weight_kg * activity

    if goal == Goal.Cut:
        kcal_min, kcal_max = base_kcal * 0.80, base_kcal * 0.90
        protein = 2.2 * weight_kg

    elif goal == Goal.Recomposition:
        kcal_min, kcal_max = base_kcal * 0.95, base_kcal * 1.05
        protein = 2.0 * weight_kg

    elif goal == Goal.Bulk:
        kcal_min, kcal_max = base_kcal * 1.10, base_kcal * 1.20
        protein = 1.8 * weight_kg

    else:
        kcal_min, kcal_max = base_kcal * 0.98, base_kcal * 1.02
        protein = 1.6 * weight_kg

    amino = {
        AminoAcid.Lysine: 0.045 * protein,
        AminoAcid.MethionineCystine: 0.022 * protein,
        AminoAcid.Threonine: 0.023 * protein,
        AminoAcid.Tryptophan: 0.006 * protein,
        AminoAcid.Leucine: 0.059 * protein,
    }

    return Requirements(
        kcal_min=kcal_min,
        kcal_max=kcal_max,
        protein=protein,
        fat=0.8 * weight_kg,
        amino_acids=amino
    )
