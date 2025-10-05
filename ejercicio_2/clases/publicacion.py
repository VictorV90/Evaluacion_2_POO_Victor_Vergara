from datetime import datetime

class Publicacion:
    def __init__(self, id_publicacion, titulo: str, anio: int):
        if not titulo or titulo.strip() == "":
            raise ValueError("El título no puede estar vacío.")
        
        if anio < 1450:
            raise ValueError(f"El año {anio} es inválido. Debe ser mayor o igual a 1450.")
            
        # 2. Asignación de Atributos Encapsulados (doble guion bajo __)
        self.__id_publicacion = id_publicacion
        self.__titulo = titulo
        self.__anio = anio
        self.__historial_eventos = [] 
        
        # 3. Registro de Evento de Creación
        self.__registrar_historial("Creación", "N/A", None, f"Id: {self.__id_publicacion}")

    # Método auxiliar privado para registrar cambios en el historial 
    def __registrar_historial(self, tipo: str, campo: str, valor_anterior, valor_nuevo):
        evento = {
            "fecha": datetime.now().strftime("%d/%m/%Y-%H:%M:%S"),
            "tipo": tipo,
            "campo": campo,
            "valor_anterior": valor_anterior,
            "valor_nuevo": valor_nuevo
        }
        self.__historial_eventos.append(evento)
    
    
    def actualizar_titulo(self, nuevo_titulo: str):
        if not nuevo_titulo or nuevo_titulo.strip() == "":
            raise ValueError("El título no puede estar vacío.")
        
        anterior = self.__titulo
        self.__titulo = nuevo_titulo
        
        self.__registrar_historial("Actualización", "título", anterior, nuevo_titulo)
    

    def actualizar_anio(self, nuevo_anio: int):
        if nuevo_anio < 1450:
            raise ValueError(f"El año {nuevo_anio} es inválido. Debe ser mayor o igual a 1450.")
        
        anterior = self.__anio
        self.__anio = nuevo_anio
        
        self.__registrar_historial("Actualización", "anio", anterior, nuevo_anio)
    
    
    def get_id_publicacion(self):
        return self.__id_publicacion
    
    def get_titulo(self):
        return self.__titulo
    
    def get_anio(self):
        return self.__anio
    
    def get_historial_eventos(self):
        return self.__historial_eventos.copy()

    def __str__(self):
        return f"Publicación ID {self.__id_publicacion} | Título: '{self.__titulo}' | Año: {self.__anio}"        
        
    