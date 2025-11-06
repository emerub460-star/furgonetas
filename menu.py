from grafo import GrafoRutas
from vehiculo import Vehiculo

print("OPTIMIZADOR DE RUTAS DE PAQUETERÍA EN COLOMBIA ")

# Crear las 5 furgonetas disponibles
furgonetas = [
    Vehiculo(1, 40, 8, 60),
    Vehiculo(2, 35, 8, 55),
    Vehiculo(3, 30, 8, 50),
    Vehiculo(4, 25, 8, 65),
    Vehiculo(5, 20, 8, 70)
]

print(" Furgonetas disponibles")
for f in furgonetas:
    print(f)


# Entrada del usuario
origen = input("Ingrese la ciudad de inicio: ").strip().capitalize()
destino = input("Ingrese la ciudad de destino: ").strip().capitalize()
paquetes = int(input("Ingrese la cantidad de paquetes a entregar: "))

# Crear grafo y buscar la mejor ruta
grafo = GrafoRutas()
mejor = grafo.buscar_mejor_ruta(origen, destino)

if mejor:
    print(" Mejor ruta encontrada:")
    print(mejor.mostrar_detalle())

    # Verificar disponibilidad de las 5 furgonetas

    print("Verificando disponibilidad de las furgonetas")

    mejor_opcion = None
    menor_tiempo = float("inf")

    for f in furgonetas:
        puede, mensaje = f.puede_realizar_entrega(mejor.distancia_total, paquetes)
        print(f"{f}, {mensaje}")
        if puede:
            tiempo_estimado = mejor.distancia_total / f.velocidad_promedio
            if tiempo_estimado < menor_tiempo:
                menor_tiempo = tiempo_estimado
                mejor_opcion = f

    # Recomendar la furgoneta ideal
    if mejor_opcion:
        print(" Recomendación:")
        print(f"La furgoneta ideal para esta entrega es la N°{mejor_opcion.id_furgoneta} "
              f"({mejor_opcion.capacidad_maxima} paquetes, {mejor_opcion.velocidad_promedio} km/h).")
    else:
        print("Ninguna furgoneta disponible puede realizar esta entrega.")
else:
    print(" No se encontraron rutas válidas o no se pudieron calcular coordenadas.")
