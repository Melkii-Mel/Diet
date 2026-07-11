from dataclasses import dataclass


@dataclass(frozen=True)
class Product:
    name: str
    price_per_gram: float

    protein_g: float
    kcal: float

    lysine: float
    methionine_cystine: float
    threonine: float
    tryptophan: float
    leucine: float
