from data_types.Product import Product
from data_types.enum.Goal import Goal
from get_requirements import get_requirements
from output import output
from solve_diet import solve_diet

products = [
    Product(
        name="Овёс",
        price_per_gram=120 / 1000,  # ~120 руб/кг
        protein_g=0.13,
        kcal=3.8,

        lysine=0.004,
        methionine_cystine=0.003,
        threonine=0.003,
        tryptophan=0.0012,
        leucine=0.008
    ),

    Product(
        name="Рис",
        price_per_gram=150 / 1000,  # ~150 руб/кг
        protein_g=0.08,
        kcal=3.6,

        lysine=0.003,
        methionine_cystine=0.004,
        threonine=0.003,
        tryptophan=0.001,
        leucine=0.007
    ),

    Product(
        name="Гречка",
        price_per_gram=180 / 1000,  # ~180 руб/кг
        protein_g=0.13,
        kcal=3.4,

        lysine=0.005,
        methionine_cystine=0.0025,
        threonine=0.0035,
        tryptophan=0.0013,
        leucine=0.0085
    ),

    Product(
        name="Чечевичка",
        price_per_gram=350 / 1000,  # ~350 руб/кг
        protein_g=0.24,
        kcal=3.5,

        lysine=0.016,
        methionine_cystine=0.004,
        threonine=0.009,
        tryptophan=0.002,
        leucine=0.017
    ),

    Product(
        name="Горох",
        price_per_gram=220 / 1000,  # ~220 руб/кг
        protein_g=0.23,
        kcal=3.4,

        lysine=0.015,
        methionine_cystine=0.0035,
        threonine=0.008,
        tryptophan=0.0018,
        leucine=0.016
    ),

    Product(
        name="Соевый текстурат",
        price_per_gram=450 / 1000,  # ~450 руб/кг
        protein_g=0.50,
        kcal=3.3,

        lysine=0.032,
        methionine_cystine=0.006,
        threonine=0.018,
        tryptophan=0.004,
        leucine=0.035
    ),

    Product(
        name="Яйца",
        price_per_gram=110 / 600,  # ~110 руб / 10 шт (~600g edible total)
        protein_g=0.13,
        kcal=1.55,

        lysine=0.009,
        methionine_cystine=0.005,
        threonine=0.006,
        tryptophan=0.0015,
        leucine=0.010
    ),

    Product(
        name="Курина грудка",
        price_per_gram=280 / 1000,  # ~280 руб/кг
        protein_g=0.19,
        kcal=2.1,

        lysine=0.016,
        methionine_cystine=0.007,
        threonine=0.009,
        tryptophan=0.0022,
        leucine=0.018
    ),

    Product(
        name="Молоток",
        price_per_gram=100 / 1000,  # ~100 руб/л
        protein_g=0.033,
        kcal=0.64,

        lysine=0.0025,
        methionine_cystine=0.001,
        threonine=0.0015,
        tryptophan=0.0005,
        leucine=0.003
    ),

    Product(
        name="Пшеничный хлеб",
        price_per_gram=150 / 1000,  # ~150 руб/кг
        protein_g=0.09,
        kcal=2.5,

        lysine=0.0025,
        methionine_cystine=0.0035,
        threonine=0.003,
        tryptophan=0.0009,
        leucine=0.006
    ),
]

requirements = get_requirements(60, Goal.RECOMPOSITION)
print(output(solve_diet(products, requirements)))
