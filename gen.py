import random
import string

# --- AJUSTES ---
OBJETIVO = "ENGINEER"
ALFABETO = string.ascii_uppercase + " "
TAM_POBLACION = 100
TASA_MUTACION = 0.1

def medir_aptitud(genoma):
    # Retorna cuántas letras coinciden 
    return sum(1 for a, b in zip(genoma, OBJETIVO) if a == b)

def mutar(genes):
    if random.random() < TASA_MUTACION:
        idx = random.randrange(len(OBJETIVO))
        lista_genes = list(genes)
        lista_genes[idx] = random.choice(ALFABETO)
        return "".join(lista_genes)
    return genes

def crear_hijo(p1, p2):
    # Cruce por punto medio + mutación
    mitad = len(OBJETIVO) // 2
    adn_hijo = p1[:mitad] + p2[mitad:]
    return mutar(adn_hijo)

# 1. Población inicial (genera strings directamente)
poblacion = ["".join(random.choices(ALFABETO, k=len(OBJETIVO))) for _ in range(TAM_POBLACION)]
generacion = 0

while True:
    # 2. Evaluación: Creamos una lista de (string, puntuación) y ordenamos (mejor arriba)
    # Aquí la aptitud máxima es len(OBJETIVO)
    ranking = sorted(poblacion, key=medir_aptitud, reverse=True)
    mejor_actual = ranking[0]
    puntos = medir_aptitud(mejor_actual)

    print(f"Gen: {generacion:03d} | Palabra: {mejor_actual} | Coincidencias: {puntos}")

    # 3. Condición de parada
    if puntos == len(OBJETIVO):
        print("\n¡Evolución completada!")
        break

    # 4. Nueva generación
    # Elitismo: pasan los 10 mejores sin cambios
    nueva_gen = ranking[:10]

    # Llena el resto seleccionando padres del top 50
    padres_potenciales = ranking[:50]
    while len(nueva_gen) < TAM_POBLACION:
        madre, padre = random.sample(padres_potenciales, 2)
        nueva_gen.append(crear_hijo(madre, padre))

    poblacion = nueva_gen
    generacion += 1