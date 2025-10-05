from ejercicio_3.clases.actividad import Actividad
from datetime import datetime

class Carrera(Actividad):
    def __init__(self, nombre_act: str, duracion_min: int, distancia_km: float):
        
        super().__init__(nombre_act, duracion_min)
        
        if distancia_km <= 0:
            raise ValueError("La distancia debe ser un número positivo.")
        
        
        self.__distancia_km = distancia_km
        
        self.__eventos_registro = []
        
        
        self.__registrar_evento_carrera("registro inicial", f"Carrera creada con una distancia de {distancia_km} km.")
        
    
    def __registrar_evento_carrera(self, tipo_evento: str, detalle: str):
        
        evento = {
            "fecha": datetime.now().strftime("%d/%m/Y - %H:%M:%S"),
            "tipo": tipo_evento,
            "detalle": detalle
        }
        self.__eventos_registro.append(evento)
        
        
    def actualizar_distancia(self, nueva_distancia: float):
        if nueva_distancia <= 0:
            raise ValueError ("La nueva distancia debe ser un número positivo.")
        
        anterior = self.__distancia_km
        self.__distancia_km = nueva_distancia
        self.__registrar_evento_carrera("Actualización", f"Distancia cambiada de {anterior} km a {nueva_distancia} km.")
        
            
    def calcular_ritmo(self):
        if self.__distancia_km <= 0:
            raise ValueError("No se puede calcular el ritmo. La distancia registrada no es válida.")
    
        duracion = self.get_duracion_min()
        ritmo = duracion / self.__distancia_km
        return round(ritmo, 2)
    
    
    
    
    
    def get_distancia_km(self):
        return self.__distancia_km
    

    def get_eventos_registro(self):
        return self.__eventos_registro.copy()
    
    