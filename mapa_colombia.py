import requests

class MapaColombia:
    def __init__(self):
        self.url = "https://nominatim.openstreetmap.org/search"

    def obtener_coordenadas(self, ciudad):
     # obtener coordenadas de una ciudad
        parametros = {
            "q": f"{ciudad}, Colombia",
            "format": "json",
            "limit": 1
        }
        respuesta = requests.get(self.url, params=parametros, headers={"User-Agent": "mi-aplicacion"})
        datos = respuesta.json()

        if not datos:
            return None

        latitud = float(datos[0]["lat"])
        longitud = float(datos[0]["lon"])
        return (latitud, longitud)

    def calcular_distancia_km(self, punto1, punto2):
        #calcular distancia entre dos puntos
        lat1, lon1 = punto1
        lat2, lon2 = punto2

        # Diferencia simple entre coordenadas (solo como estimación)
        diferencia_lat = abs(lat2 - lat1)
        diferencia_lon = abs(lon2 - lon1)

        # Cada grado de latitud/longitud equivale aproximadamente a 111 km en la Tierra.
        distancia_aproximada = (diferencia_lat + diferencia_lon) * 111
        return round(distancia_aproximada, 2)
