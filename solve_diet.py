import numpy as np
from scipy.optimize import linprog, OptimizeResult

from data_types.Diet import Diet
from data_types.Product import Product
from data_types.Requirements import Requirements


def solve_diet(products: list[Product], req: Requirements):
    costs = np.array([p.price_per_gram for p in products])

    a_ub = []
    b_ub = []

    # sum protein_i x_i ≥ req.protein
    a_ub.append([-p.protein_g for p in products])
    b_ub.append(-req.protein)

    # sum AA_i x_i ≥ requirement
    for aa, target in req.amino_acids.items():
        a_ub.append([
            -getattr(p, aa.value)
            for p in products
        ])
        b_ub.append(-target)

    kcal_vec = [p.kcal for p in products]

    # kcal >= min
    a_ub.append([-k for k in kcal_vec])
    b_ub.append(-req.kcal_min)

    # kcal <= max
    a_ub.append([k for k in kcal_vec])
    b_ub.append(req.kcal_max)

    bounds = [(0, None) for _ in products]

    # noinspection PyDeprecation
    res: OptimizeResult = linprog(
        c=costs,
        A_ub=np.array(a_ub),
        b_ub=np.array(b_ub),
        bounds=bounds,
        method="highs"
    )

    if not res.success:
        raise ValueError(f"Diet optimization failed: {res.message}")

    return Diet({
        product: float(amount)
        for product, amount in zip(products, res.x)
    }, float(res.fun))
