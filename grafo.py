from ruta import Ruta
from mapa_colombia import MapaColombia

class GrafoRutas:
    def __init__(self):
        self.mapa = MapaColombia()
        self.rutas = []

    def generar_rutas(self, origen, destino):
       #generar rutas posibles entre dos ciudades
        self.rutas = [
            Ruta("Ruta 1 (por Armenia)", [origen, "Armenia", "Pereira", destino]),
            Ruta("Ruta 2 (por Honda)", [origen, "Honda", "Medellín", destino]),
            Ruta("Ruta 3 (directa)", [origen, destino])
        ]

    def buscar_mejor_ruta(self, origen, destino):
       #calcular la mejor ruta entre dos ciudades
        self.generar_rutas(origen, destino)
        for ruta in self.rutas:
            ruta.calcular_distancia(self.mapa)
        return self._mejor_ruta_recursiva(self.rutas, 0, None)

    def _mejor_ruta_recursiva(self, rutas, indice, mejor):
        #funcion recursiva para encontrar la mejor ruta
        if indice == len(rutas):
            return mejor
        actual = rutas[indice]
        if mejor is None or actual.distancia_total < mejor.distancia_total:
            mejor = actual
        return self._mejor_ruta_recursiva(rutas, indice + 1, mejor)
