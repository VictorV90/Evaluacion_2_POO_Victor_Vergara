from datetime import datetime

class CuerpoCeleste:

    __contador_id = 0

    def __init__(self, nombre: str, masa_kg: float):
        
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío.")
        if masa_kg <= 0:
            raise ValueError("La masa debe ser un número positivo.")
            
            
        CuerpoCeleste.__contador_id += 1
        self.__id_celeste = CuerpoCeleste.__contador_id
        self.__nombre = nombre
        self.__masa_kg = masa_kg
        self.__historial_eventos = []

        self.__registrar_historial("creación", f"Objeto '{nombre}' creado.")

    def __registrar_historial(self, tipo_evento: str, detalle: str):
        evento = {
            "fecha": datetime.now(),
            "tipo": tipo_evento,
            "detalle": detalle
        }
        self.__historial_eventos.append(evento)

    

    def actualizar_nombre(self, nuevo_nombre: str):
        if not nuevo_nombre or nuevo_nombre.strip() == "":
            raise ValueError("El nuevo nombre no puede estar vacío.")
        
        anterior = self.__nombre
        self.__nombre = nuevo_nombre
        self.__registrar_historial("actualización", f"Nombre cambiado de '{anterior}' a '{nuevo_nombre}'")

    def actualizar_masa(self, nueva_masa: float):
        if nueva_masa <= 0:
            raise ValueError("La nueva masa debe ser un número positivo.")
            
        anterior = self.__masa_kg
        self.__masa_kg = nueva_masa
        self.__registrar_historial("actualización", f"Masa cambiada de {anterior} kg a {nueva_masa} kg")

    

    def obtener_fecha_ultima_actualizacion_masa(self):
        for evento in reversed(self.__historial_eventos):
            if "Masa cambiada" in evento["detalle"]: 
                return evento["fecha"].strftime("%d/%m/%Y %H:%M:%S")
        return "N/A"

    def contar_modificaciones(self):
        return len(self.__historial_eventos) - 1

    def consultar_ficha(self):
        print(f"\n--- Ficha de: {self.get_nombre().upper()} ---")
        print(f"ID: {self.get_id_celeste()}")
        print(f"Masa: {self.get_masa_kg()} kg")
        print("-" * 30)
        print(f"Número de Modificaciones: {self.contar_modificaciones()}")
        print(f"Última Actualización de Masa: {self.obtener_fecha_ultima_actualizacion_masa()}")
        print("---------------------------------")
    
    
    def get_id_celeste(self):
        return self.__id_celeste

    def get_nombre(self):
        return self.__nombre

    def get_masa_kg(self):
        return self.__masa_kg

    def get_historial_eventos(self):
        return self.__historial_eventos.copy()