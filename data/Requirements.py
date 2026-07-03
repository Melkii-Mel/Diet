from dataclasses import dataclass

from data.enum.AminoAcid import AminoAcid


@dataclass
class Requirements:
    kcal_min: float
    kcal_max: float

    protein: float
    fat: float

    amino_acids: dict[AminoAcid, float]
