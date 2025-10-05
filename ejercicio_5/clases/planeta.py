
from .cuerpo_celeste import CuerpoCeleste
import math

class Planeta(CuerpoCeleste):
    
    def __init__(self, nombre: str, masa_kg: float, radio_km: float, distancia_sol_km: float):
        super().__init__(nombre, masa_kg)
        
        
        if radio_km <= 0:
            raise ValueError("El radio debe ser un número positivo.")
        if distancia_sol_km <= 0:
            raise ValueError("La distancia al sol debe ser un número positivo.")
            
        
        self.__radio_km = radio_km
        self.__distancia_sol_km = distancia_sol_km

    

    def actualizar_radio(self, nuevo_radio: float):
        """Actualiza el radio del planeta."""
        if nuevo_radio <= 0:
            raise ValueError("El nuevo radio debe ser un número positivo.")
        
        anterior = self.__radio_km
        self.__radio_km = nuevo_radio
        
        detalle = f"Radio cambiado de {anterior} km a {nuevo_radio} km"
        self.get_historial_eventos().append({
            "fecha": "ahora",
            "tipo": "actualización",
            "detalle": detalle
        })

    def actualizar_distancia_sol(self, nueva_distancia: float):
        """Actualiza la distancia al sol del planeta."""
        if nueva_distancia <= 0:
            raise ValueError("La nueva distancia al sol debe ser un número positivo.")
            
        anterior = self.__distancia_sol_km
        self.__distancia_sol_km = nueva_distancia
        detalle = f"Distancia al sol cambiada de {anterior} km a {nueva_distancia} km"
        self.get_historial_eventos().append({
            "fecha": "ahora",
            "tipo": "actualización",
            "detalle": detalle
        })

    

    def calcular_densidad(self):
        """Calcula la densidad aproximada del planeta en kg/km³."""
        volumen = (4/3) * math.pi * (self.__radio_km ** 3)
        if volumen == 0:
            return 0 
            
        masa = self.get_masa_kg()
        densidad = masa / volumen
        return densidad

    def comparar_distancia(self, otro_planeta):

        if not isinstance(otro_planeta, Planeta):
            raise TypeError("Solo se pueden comparar distancias entre planetas.")
            
        if self.__distancia_sol_km < otro_planeta.get_distancia_sol_km():
            return f"{self.get_nombre()} está más cerca del sol que {otro_planeta.get_nombre()}."
        elif self.__distancia_sol_km > otro_planeta.get_distancia_sol_km():
            return f"{otro_planeta.get_nombre()} está más cerca del sol que {self.get_nombre()}."
        else:
            return f"{self.get_nombre()} y {otro_planeta.get_nombre()} están a la misma distancia del sol."

    
    def get_radio_km(self):
        return self.__radio_km

    def get_distancia_sol_km(self):
        return self.__distancia_sol_km