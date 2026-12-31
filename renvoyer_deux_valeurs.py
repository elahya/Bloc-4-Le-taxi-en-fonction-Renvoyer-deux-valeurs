# this is  first version  :
"""

def calculation(a, b):
    somme = a + b
    difference = a - b
    return somme, difference


somme, difference = calculation(12, 5)
print(calculation(12,5))"""

# this is an improved version


def calculation_somme(a, b):

    somme = a + b
    return somme


a = int(input("entre number 1 :"))
b = int(input("entre number 2 :"))


def culculation_difference(a, b):

    difference = a - b
    return difference


x = int(input("entre number 1 :"))
y = int(input("entre number 2 :"))

print(tuple((calculation_somme(a, b), culculation_difference(x, y))))