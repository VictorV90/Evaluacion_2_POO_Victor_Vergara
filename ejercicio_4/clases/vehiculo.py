from datetime import datetime

class Vehiculo:
    __contador_id = 0
    
    def __init__(self, patente: str, peso_kg: float, usuario: str):
        if not patente or patente.strip() == "":
            raise ValueError("La patente no puede estar vacía.")
        if peso_kg <= 0:
            raise ValueError("El peso debe ser un número positivo.")
        
        
        Vehiculo.__contador_id +=1
        self.__id_vehiculo = Vehiculo.__contador_id
        self.__patente = patente
        self.__peso_kg = peso_kg
        self.__estado = "habilitado"
        self.__historial_eventos = []
        
        self.__registrar_historial("creación", f"Vehículo patente {patente} registrado.", usuario)
    
    def __registrar_historial(self, tipo_evento: str, detalle: str, usuario: str):
        evento = {
            "fecha": datetime.now(),
            "usuario": usuario,
            "tipo": tipo_evento,
            "detalle": detalle
        }
        self.__historial_eventos.append(evento)
        
        
    
    def actualizar_peso(self, nuevo_peso_kg: float, usuario: str):
        if self.get_estado() == "inhabilitado":
            raise PermissionError("Operación no permitida. El vehículo está inhabilitado.")
        
        if nuevo_peso_kg <= 0:
            raise ValueError("El nuevo peso debe ser un número positivo.")
        
        anterior = self.__peso_kg
        self.__peso_kg = nuevo_peso_kg
        self.__registrar_historial("actualización de peso", f"peso cambiado de {anterior} kg a {nuevo_peso_kg} kg.", usuario)
        
    def inhabilitar(self, motivo: str, usuario: str):
        if self.__estado == "inhabilitado":
            print("El vehículo ya se encuentra inhabilitado.")
            return
        
        self.__estado = "inhabilitado"
        self.__registrar_historial("cambio de estado", f"Inhabilitado. Motivo: {motivo}", usuario)
        
    
    def habilitar(self, motivo: str, usuario: str):
        if self.__estado == "habilitado":
            print("El vehículo ya se encuentra habilitado.") 
        
        self.__estado = "habilitado"
        self.__registrar_historial("cambio de estado", f"Habilitado. Motivo: {motivo}", usuario)
        
    def consultar_fecha_ultimo_pesaje(self):
        for evento in reversed(self.__historial_eventos):
                if evento["tipo"] == "actualización de peso":
                    return evento["fecha"].strftime("%d/%m/%Y - %H:%M:%S")
        return "N/A"
    
    def contar_cambios_estado(self):
        
        contador = 0
        for evento in self.__historial_eventos:
            if evento["tipo"] == "cambio de estado":
                contador += 1
        return contador
        
        

    def consultar_ficha(self):
        print("\n ficha del vehículo ")
        print(f"ID: {self.__id_vehiculo}")
        print(f"Patente: {self.__patente}")
        print(f"Estado: {self.get_estado().upper()}")
        print("-" * 25)
        print(f"Peso Actual: {self.get_peso_kg()} kg")
        print(f"Fecha último pesaje: {self.consultar_fecha_ultimo_pesaje()}")
        print(f"Total cambios de estado: {self.contar_cambios_estado()}")
        print("-------------------------")  
        
        
    def get_id_vehiculo(self):
        return self.__id_vehiculo
        
    def get_patente(self):
        return self.__patente
    
    def get_peso_kg(self):
        return self.__peso_kg
    
    def get_estado(self):
        return self.__estado
    
    def get_historial_eventos(self):
        return self.__historial_eventos.copy()