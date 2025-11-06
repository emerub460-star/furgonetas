class Ruta:
    def __init__(self, nombre, ciudades):
        self.nombre = nombre
        self.ciudades = ciudades
        self.distancia_total = 0

    def calcular_distancia(self, mapa):
        self.distancia_total = 0
        for i in range(len(self.ciudades) - 1):
            origen = mapa.obtener_coordenadas(self.ciudades[i])
            destino = mapa.obtener_coordenadas(self.ciudades[i + 1])
            if origen and destino:
                self.distancia_total += mapa.calcular_distancia_km(origen, destino)
        return round(self.distancia_total, 2)

    def mostrar_detalle(self):
        recorrido = " → ".join(self.ciudades)
        return f"{self.nombre}: {recorrido} | Distancia total: {self.distancia_total:.2f} km"

