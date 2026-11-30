from itertools import islice

def comparar(listas):
    n = len(next(iter(listas.values())))
    if any(len(l) != n for l in listas.values()):
        raise ValueError("Las listas deben tener la misma longitud")
    n1, l1 = next(iter(listas.items()))  # primera lista
    for n2, l2 in islice(listas.items(), 1, None):  # el resto
        iguales = sum(x == y for x, y in zip(l1, l2))
        distancia = sum(abs(x - y) for x, y in zip(l1, l2))
        print(f"{n1}-{n2}: iguales = {iguales}, distancia = {distancia}")


Real = [134, 116, 52, 13, 11, 7, 4, 5, 3, 3, 0, 2]
Fernan = [115, 120, 68, 12, 11, 7, 5, 4, 3, 3, 1, 1]
Juampe = [112, 132, 65, 9, 11, 7, 3, 4, 2, 3, 1, 1]
comparar({"Real": Real, "Fernan": Fernan, "Juampe": Juampe})