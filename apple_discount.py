
def apply_discount(product, discount):
    price = int(product['цена'] * (1.0 - discount))
    assert  0 <= price <= product ['цена']
    return price
shoes = 13500
produ = 'туфли'
apply_discount(shoes, 0.25)