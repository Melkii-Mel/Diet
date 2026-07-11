from enum import Enum, auto


class Nutrient(Enum):
    KCAL = auto()

    PROTEIN = auto()
    FAT = auto()
    FIBER = auto()

    LYSINE = auto()
    METHIONINE_CYSTINE = auto()
    THREONINE = auto()
    TRYPTOPHAN = auto()
    LEUCINE = auto()
    ISOLEUCINE = auto()
    VALINE = auto()
    PHENYLALANINE_TYROSINE = auto()
    HISTIDINE = auto()

    FAT_SATURATED = auto()
    FAT_MONOUNSATURATED = auto()
    FAT_POLYUNSATURATED = auto()

    OMEGA3 = auto()
    OMEGA6 = auto()

    CALCIUM = auto()
    PHOSPHORUS = auto()
    MAGNESIUM = auto()
    SODIUM = auto()
    POTASSIUM = auto()
    CHLORIDE = auto()

    IRON = auto()
    ZINC = auto()
    COPPER = auto()
    SELENIUM = auto()
    IODINE = auto()

    VITAMIN_A = auto()
    VITAMIN_D = auto()
    VITAMIN_E = auto()

    VITAMIN_C = auto()

    B1 = auto()  # thiamine
    B2 = auto()  # riboflavin
    B3 = auto()  # niacin
    B5 = auto()  # pantothenic acid
    B6 = auto()
    B7 = auto()  # biotin
    B9 = auto()  # folate
    B12 = auto()
