from data_types.Diet import Diet


def output(diet: Diet):
    result = "Состав: \n"
    for product in diet.products:
        g = diet.products[product]
        if g <= 0: continue
        result += f"{product.name}: {g:.3f}г.\n"
    result += f"Стоимость: {diet.total_cost:.2f}руб./день"
    return result
