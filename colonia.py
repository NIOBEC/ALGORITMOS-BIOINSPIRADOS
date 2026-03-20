import random

# Configuración inicial
dist = [[0, 2, 9, 10, 7], [2, 0, 6, 4, 3], [9, 6, 0, 8, 5], [10, 4, 8, 0, 6], [7, 3, 5, 6, 0]]
n, n_hormigas, n_iter = len(dist), 5, 20
a, b, evap, Q = 1, 2, 0.5, 100
fero = [[1.0] * n for _ in range(n)]

mejor_ruta, mejor_dist = None, float('inf')

def calcular_costo(r):
    return sum(dist[r[i]][r[i+1]] for i in range(len(r)-1))

def mover_hormiga():
    camino = [random.randint(0, n-1)]
    while len(camino) < n:
        actual, libres = camino[-1], [i for i in range(n) if i not in camino]
        # Cálculo de probabilidades en una sola línea
        pesos = [(fero[actual][proximo]**a) * ((1/dist[actual][proximo])**b) for proximo in libres]
        camino.append(random.choices(libres, weights=pesos)[0])
    return camino + [camino[0]]

# Bucle Principal
for gen in range(n_iter):
    rutas = [(r := mover_hormiga(), calcular_costo(r)) for _ in range(n_hormigas)]
    
    # Actualizar Récord
    local_mejor = min(rutas, key=lambda x: x[1])
    if local_mejor[1] < mejor_dist:
        mejor_ruta, mejor_dist = local_mejor

    # Evaporación y Depósito (Compacto)
    for i in range(n):
        for j in range(n): fero[i][j] *= (1 - evap)
    
    for r, d in rutas:
        deposito = Q / d
        for i in range(n):
            fero[r[i]][r[i+1]] += deposito
            fero[r[i+1]][r[i]] += deposito

    print(f"Gen {gen+1}: Distancia = {mejor_dist}")

print(f"\nResultado: {mejor_ruta} con distancia {mejor_dist}")