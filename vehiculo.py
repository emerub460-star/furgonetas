class Vehiculo:
    def __init__(self, id_furgoneta, capacidad_maxima, horas_disponibles, velocidad_promedio=60):
       #velocidad furgoneta en km/h
        self.id_furgoneta = id_furgoneta
        self.capacidad_maxima = capacidad_maxima
        self.horas_disponibles = horas_disponibles
        self.velocidad_promedio = velocidad_promedio
        self.carga_actual = 0

    def puede_realizar_entrega(self, distancia, paquetes):
     #verifica si la furgoneta puede realizar la entrega
        tiempo_estimado = distancia / self.velocidad_promedio  # en horas
        if paquetes > self.capacidad_maxima:
            return False, f" Supera la capacidad máxima ({self.capacidad_maxima} paquetes)."
        if tiempo_estimado > self.horas_disponibles:
            return False, f" No alcanza el tiempo disponible ({self.horas_disponibles} h)."
        return True, f" Entrega posible. Tiempo estimado: {tiempo_estimado:.2f} h."

    def __str__(self):
        return (f"Furgoneta {self.id_furgoneta} | Capacidad: {self.capacidad_maxima} paquetes "
                f"| Horas: {self.horas_disponibles} | Velocidad promedio: {self.velocidad_promedio} km/h")
