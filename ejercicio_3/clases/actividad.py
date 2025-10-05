from datetime import datetime

class Actividad:
    
    
    __contador_id = 0

    def __init__(self, nombre_act: str, duracion_min: int):
        if not nombre_act or nombre_act.strip() == "":
            raise ValueError ("El nombre de la actividad no puede estar vacío.")
        if duracion_min < 1:
            raise ValueError(f"La duración '{duracion_min}' es inválida. Debe ser mayor o igual a 1 minuto.")
        
        Actividad.__contador_id +=1
        
        
        self.__id_actividad = Actividad.__contador_id
        
        self.__nombre_act = nombre_act
        self.__duracion_min = duracion_min
        self.__historial_eventos = []
        
        
        self.__registrar_historial("Creación:", f"Actividad '{self.__nombre_act}' creada con ID {self.__id_actividad}")
    
    
    def __registrar_historial(self, tipo_evento: str, detalle: str):
        
        evento = {
            "fecha": datetime.now().strftime("%d/%m/%Y-%H:%M:%S"),
            "tipo": tipo_evento,
            "detalle": detalle
        }
        self.__historial_eventos.append(evento)
    
    def actualizar_nombre(self,nuevo_nombre_act: str):
        if not nuevo_nombre_act or nuevo_nombre_act.strip() == "":
            raise ValueError("El nuevo nombre no puede estar vacío.")
        
        anterior = self.__nombre_act
        self.__nombre_act = nuevo_nombre_act
        self.__registrar_historial("Actualización", f"Actividad cambiada de '{anterior}' a {nuevo_nombre_act} ")
        
        
    def actualizar_duracion(self, nueva_duracion: int):
        
        if nueva_duracion < 1:
            raise ValueError (f"La nueva duración '{nueva_duracion}' es inválida. Debe ser mayor o igual a 1")
        
        anterior = self.__duracion_min
        self.__duracion_min = nueva_duracion
        self.__registrar_historial("Actualización", f"Duración cambiada de '{anterior}' a {nueva_duracion} min.")
        
        
        
        
        
    def get_id_actividad(self):
        return self.__id_actividad
    
    def get_nombre_act(self):
        return self.__nombre_act
    
    def get_duracion_min(self):
        return self.__duracion_min
    
    def get_historial_eventos(self):
        return self.__historial_eventos.copy()
    
    def __str__(self):
        return f"Actividad ID: {self.__id_actividad} / Nombre: '{self.__nombre_act}' / duración: {self.__duracion_min} min."