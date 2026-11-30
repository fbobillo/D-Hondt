from fractions import Fraction

# ---------------- PARÁMETROS ----------------
ESCANOS = 7        # escaños a repartir en la provincia
UMBRAL = 3           # umbral electoral en % (3 = 3%)
K = 3                # los partidos desde el K+1 en adelante se suman como una coalición
#VOTOS = [4158, 815, 2747, 1846, 170, 22] # A Coruña
#VOTOS = [3633, 2101, 2765, 990] # Alicante
#VOTOS = [4070, 2083, 3191, 239, 29] # Albacete
#VOTOS = [3899, 2608, 2754, 212, 136, 19] # Almería
#VOTOS = [2941, 1998, 1311, 521, 2657, 248, 33] # Álava
#VOTOS = [3386, 1775, 3294, 1096, 60] # Asturias: PSOE -> FA
#VOTOS = [1717, 1023, 880, 2967, 1936, 974] # Barcelona
#VOTOS = [2074, 1428, 348, 2849, 2822, 267, 37] # Bizkaia
#VOTOS = [3809, 1739, 3822, 209, 46 ] # Cáceres
#VOTOS = [3197, 1979, 2580, 1550, 195, 21] # Cádiz. Toda izquierda: VOX -> Progreso
#VOTOS = [4337, 1658, 3468, 253, 46 ] # Cantabria
#VOTOS = [3374, 2036, 2959, 1156] # Castellón
#VOTOS = [3678, 1786, 2781, 975, 343, 23] # Córdoba. VOX -> FA/AA
#VOTOS = [3941, 1998, 3503, 182, 34] # Cuenca
#VOTOS = [1819, 1100, 262, 2525, 3857, 214, 37] # Guipúzcoa
#VOTOS = [1252, 1233, 1780, 2840, 2042, 421] # Girona. Toda izquierda: VOX -> Progreso
#VOTOS = [3487, 2097, 2987, 796, 231, 28] # Granada. VOX -> FA/AA
#VOTOS = [3607, 2275, 3211, 366, 51]
#VOTOS = [3399, 2039, 3209, 723, 25] # Huelva
#VOTOS = [3795, 1696, 3431, 606, 40] # Huesca. Toda izquierda: PP -> Progreso
#VOTOS = [3454, 2025, 2743, 1278] # Islas Baleares
#VOTOS = [3638, 2006, 3420, 369, 200, 29] # Jaén
#VOTOS = [3919, 1765, 3682, 227, 31] # La Rioja
#VOTOS = [2809, 1909, 1097, 2888, 745] # Las Palmas
#VOTOS = [3965, 1695, 3652, 208, 34] # León
#VOTOS = [1705, 1022, 1583, 2738, 2339, 250] # Lleida. Toda izquierda: Junts -> Progreso
#VOTOS = [4993, 556, 2975, 1179, 75, 15] # Lugo. Toda izquierda: PP -> Progreso
#VOTOS = [4004, 1614, 2519, 1239, 100] # Madrid. Toda izquierda: PP -> Progreso
#VOTOS = [3560, 2191, 2351, 1108, 284, 24] # Málaga. Toda izquierda: Vox -> Progreso
#VOTOS = [4039, 2492, 2630, 369, 36] # Murcia
#VOTOS = [2992, 808, 3169, 2160, 348, 36] # Navarra
#VOTOS = [5030, 575, 2937, 1158, 68, 13] # Orense. Toda izquierda: PP -> Progreso
#VOTOS = [4245, 1690, 3435, 203, 33] # Palencia
#VOTOS = [3909, 692, 3182, 1708, 213, 26] # Pontevedra
#VOTOS = [4721, 1744, 2996, 179, 32] # Salamanca
#VOTOS = [2975, 1948, 1010, 3003, 510] # Santa Cruz de Tenerife
#VOTOS = [4359, 1770, 3175, 276, 45] # Segovia
#VOTOS = [3191, 1682, 2880, 1450, 304, 35] # Sevilla
#VOTOS = [4441, 1140, 3209, 140, 32] # Soria
#VOTOS = [1566, 1474, 914, 2947, 2142, 429] # Tarragona
#VOTOS = [3614, 1894, 3259, 158, 50] # Teruel
#VOTOS = [3762, 2365, 3176, 273, 38] # Toledo
#VOTOS = [3299, 1968, 2642, 1575] # Valencia
#VOTOS = [4363, 1610, 3284, 278, 40] # Valladolid
#VOTOS = [4467, 1733, 3263, 170, 31] # Zamora
VOTOS = [3638, 1895, 2680, 1319, 38] # Zaragoza
NOMBRES = ["PP", "VOX", "PSOE", "Izquierdas"]
#NOMBRES = ["PNV", "PP", "VOX", "PSOE", "Bildu", "Izquierdas"]
#NOMBRES = None
#NOMBRES = ["PP", "VOX", "Junts", "PSOE", "Izquierdas"]   # o None para nombres automáticos
TOTAL = 10000        # votos válidos totales (100.00%)
# --------------------------------------------

# Agrupación: primeros K partidos individuales + coalición con el resto
nombres = [f"Partido {i + 1}" for i in range(min(K, len(VOTOS)))]
votos = VOTOS[:K]
resto = VOTOS[K:]
if resto:
    nombres.append(f"Partido {len(votos) + 1} (coalición)")
    votos.append(sum(resto))

# Si hay nombres definidos, se usan en lugar de los automáticos
if NOMBRES:
    for i, nombre in enumerate(NOMBRES[:len(nombres)]):
        nombres[i] = nombre

blancos = TOTAL - sum(votos)
if blancos < 0:
    raise ValueError(f"La suma de votos ({sum(votos)}) supera el total ({TOTAL})")

# Partidos que superan el umbral (los blancos nunca obtienen escaño)
umbral_votos = UMBRAL * 100
elegibles = [i for i, v in enumerate(votos) if v >= umbral_votos]

# Reparto D'Hondt: cada escaño va al mayor cociente votos/(escaños+1)
# Se usa Fraction para evitar errores de coma flotante en los empates.
# Desempate: más votos, y después el primer partido de la lista.
escanos = [0] * len(votos)
for _ in range(ESCANOS):
    if not elegibles:
        break
    ganador = max(elegibles,
                  key=lambda i: (Fraction(votos[i], escanos[i] + 1), votos[i], -i))
    escanos[ganador] += 1

# Resultados
#print(f"Escaños: {ESCANOS} | Umbral: {UMBRAL}% | K = {K}\n")
#print(f"{'Candidatura':<28}{'Votos %':>9}{'Escaños':>9}")
for i, nombre in enumerate(nombres):
    #marca = "" if i in elegibles else "  (bajo umbral)"
    #print(f"{nombre:<28}{votos[i] / 100:>9.2f}{escanos[i]:>9}{marca}")
    print(f"{nombre:<28}{escanos[i]:>9}")
#print(f"{'Blancos':<28}{blancos / 100:>9.2f}{0:>9}")
#print(f"\nTotal escaños repartidos: {sum(escanos)}")