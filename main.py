x = 1 +2
if x == 3:
    print(x)


def my_function(x, y):
    return x + y


def calculate_total(price, tax_rate, discount=0):
    total = price * (1 + tax_rate) - discount
    if total < 0:
        return 0
    return total

name: str = "Dara"
age: int = 30

def add(a:int, b:int)->int:
    return a + b




