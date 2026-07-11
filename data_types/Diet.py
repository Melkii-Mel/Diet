from dataclasses import dataclass

from types.Product import Product


@dataclass
class Diet:
    products: dict[Product, float]
    total_cost: float
