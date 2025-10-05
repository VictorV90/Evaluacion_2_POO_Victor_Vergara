from .vehiculo import Vehiculo 
from datetime import datetime

class Auto(Vehiculo):
    
    
    def __init__(self, patente: str, peso_kg: float, usuario: str, 
                asientos_totales: int, sistema_retencion_infantil: str = "no"):
        
        super().__init__(patente, peso_kg, usuario)
        
        if asientos_totales < 1:
            raise ValueError("El número de asientos debe ser como mínimo 1.")
            
        self.__asientos_totales = asientos_totales
        self.__ocupantes_actuales = 0 
        self.__sistema_retencion_infantil = sistema_retencion_infantil.lower()
        self.__eventos_ocupacion = []
        
        self.__registrar_evento_ocupacion("configuración inicial", 
                                        f"Auto configurado con {asientos_totales} asientos.")



    def __registrar_evento_ocupacion(self, accion: str, detalle: str):
        evento = {
            "fecha": datetime.now(),
            "accion": accion,
            "detalle": detalle
        }
        self.__eventos_ocupacion.append(evento)



    def subir_personas(self, n: int, usuario: str):
        if self.get_estado() == "inhabilitado":
            raise PermissionError("Operación no permitida: El vehículo está inhabilitado.")
        
        if self.__ocupantes_actuales + n > self.__asientos_totales:
            raise ValueError(f"No se pueden subir {n} personas. Excede la capacidad de {self.__asientos_totales} asientos.")
        
        anterior = self.__ocupantes_actuales
        self.__ocupantes_actuales += n
        self.__registrar_evento_ocupacion("subir", f"Suben {n} personas. Ocupantes: {anterior} -> {self.__ocupantes_actuales}")
        
        self.get_historial_eventos().append({
            "fecha": datetime.now(),
            "usuario": usuario,
            "tipo": "operación",
            "detalle": f"Subieron {n} personas."
        })

    def bajar_personas(self, n: int, usuario: str):
        """Baja 'n' personas del auto, validando la ocupación."""
        if self.get_estado() == "inhabilitado":
            raise PermissionError("Operación no permitida: El vehículo está inhabilitado.")
            
        if self.__ocupantes_actuales - n < 0:
            raise ValueError(f"No se pueden bajar {n} personas. Solo hay {self.__ocupantes_actuales} ocupantes.")
            
        anterior = self.__ocupantes_actuales
        self.__ocupantes_actuales -= n
        self.__registrar_evento_ocupacion("bajar", f"Bajan {n} personas. Ocupantes: {anterior} -> {self.__ocupantes_actuales}")
        self.get_historial_eventos().append({
            "fecha": datetime.now(),
            "usuario": usuario,
            "tipo": "operación",
            "detalle": f"Bajaron {n} personas."
        })

    def vaciar_auto(self, motivo: str, usuario: str):
        """Desocupa todos los asientos del auto."""
        if self.get_estado() == "inhabilitado":
            raise PermissionError("Operación no permitida: El vehículo está inhabilitado.")

        anterior = self.__ocupantes_actuales
        self.__ocupantes_actuales = 0
        self.__registrar_evento_ocupacion("vaciar", f"Auto vaciado. Ocupantes: {anterior} -> 0. Motivo: {motivo}")
        self.get_historial_eventos().append({
            "fecha": datetime.now(),
            "usuario": usuario,
            "tipo": "operación",
            "detalle": f"Se vació el auto. Motivo: {motivo}"
        })

    def reconfigurar_asientos(self, nuevo_total: int, motivo: str, usuario: str):
        """Cambia el número total de asientos, si es posible."""
        if self.get_estado() == "inhabilitado":
            raise PermissionError("Operación no permitida: El vehículo está inhabilitado.")
        
        if nuevo_total < 1:
            raise ValueError("El nuevo total de asientos debe ser como mínimo 1.")
            
        if self.__ocupantes_actuales > nuevo_total:
            raise ValueError(f"No se pueden reconfigurar los asientos a {nuevo_total} porque hay {self.__ocupantes_actuales} personas a bordo.")
            
        anterior = self.__asientos_totales
        self.__asientos_totales = nuevo_total
        
        self.get_historial_eventos().append({
            "fecha": datetime.now(),
            "usuario": usuario,
            "tipo": "reconfiguración",
            "detalle": f"Asientos cambiados de {anterior} a {nuevo_total}. Motivo: {motivo}"
        })

    
    def get_asientos_totales(self):
        return self.__asientos_totales
        
    def get_ocupantes_actuales(self):
        return self.__ocupantes_actuales

    def get_sistema_retencion_infantil(self):
        return self.__sistema_retencion_infantil
        
    def get_eventos_ocupacion(self):
        return self.__eventos_ocupacion.copy()