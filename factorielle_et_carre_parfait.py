# Fonction 1 : Factorielle

def factorielle(n):
    resultat = 1

    for i in range(1, n + 1):
        resultat = resultat * i

    return resultat


# Fonction 2 : Carré parfait

def est_carre_parfait(nombre):
    i = 0

    while i * i <= nombre:
        if i * i == nombre:
            return True

        i = i + 1

    return False


# Tests

assert factorielle(5) == 120
assert factorielle(0) == 1

assert est_carre_parfait(49) == True
assert est_carre_parfait(50) == False
assert est_carre_parfait(0) == True


# Affichage des résultats

print("Factorielle de 5 :", factorielle(5))
print("Factorielle de 0 :", factorielle(0))

print("49 est un carré parfait :", est_carre_parfait(49))
print("50 est un carré parfait :", est_carre_parfait(50))
print("0 est un carré parfait :", est_carre_parfait(0))