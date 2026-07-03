from dataclasses import dataclass

from data.Product import Product


@dataclass
class Diet:
    products: dict[Product, float]
    total_cost: float
