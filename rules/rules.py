from data_types import Params
from data_types.Range import Range
from electrolytes import build_rules_for_electrolytes
from fats import build_rules_for_fats
from kcal import kcal
from protein import protein
from amino_acids import build_rules_for_amino_acids
from trace_minerals import build_rules_for_trace_minerals
from vitamins import build_rules_for_vitamins
from data_types.enum.Nutrient import Nutrient

RULES = {
    Nutrient.KCAL: kcal,
    Nutrient.PROTEIN: protein,
    Nutrient.FAT: lambda p: Range(0.7, None) * Params.weight(p),
    Nutrient.FIBER: lambda p: kcal(p) * 0.014,
}

OPTIONAL_RULES = {
    Nutrient.OMEGA3: lambda: Range(1.6, 2.0),
    Nutrient.OMEGA6: lambda: Range(5, 10)
}

RULES.update(build_rules_for_amino_acids())
OPTIONAL_RULES.update(build_rules_for_fats())
OPTIONAL_RULES.update(build_rules_for_electrolytes())
OPTIONAL_RULES.update(build_rules_for_trace_minerals())
OPTIONAL_RULES.update(build_rules_for_vitamins())
