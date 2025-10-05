from ejercicio_2.clases.publicacion import Publicacion
from datetime import datetime

class Libro(Publicacion):

    def __init__(self, id_publicacion, titulo: str, anio: int, paginas_totales: int):
        super().__init__(id_publicacion, titulo, anio) 

        if paginas_totales <= 0:
            raise ValueError("El total de páginas debe ser un número mayor a cero.")

        
        self.__paginas_totales = paginas_totales
        self.__paginas_leidas = 0 
        self.__eventos_lectura = []
        
        self.__registrar_evento_lectura("Creación", 0, 0)
        
        
    def __registrar_evento_lectura(self, accion: str, paginas_registradas: int, acumulado_final: int):
        evento = {
            "fecha":datetime.now().strftime("%d/%m/%Y-%H:%M:%S"),
            "accion": accion,
            "paginas_registradas": paginas_registradas,
            "acumulado": acumulado_final
        }
        self.__eventos_lectura.append(evento)
        
    
    def leer(self, paginas: int):
        if paginas <= 0:
            raise ValueError("La cantidad de páginas a leer debe ser un número positivo (mayor a cero).")
        
        paginas_restantes = self.__paginas_totales - self.__paginas_leidas
        
        if paginas > paginas_restantes:
            raise ValueError(f"Intento de leer {paginas} páginas excedido, Quedan {paginas_restantes} restantes.")
        
        self.__paginas_leidas += paginas
        self.__registrar_evento_lectura("Lectura", paginas, self.__paginas_leidas)
        
    
    def consultar_progreso(self) -> float:
        if self.__paginas_totales == 0:
            return 0.0
        
        progreso = (self.__paginas_leidas / self.__paginas_totales) * 100
        return round(progreso, 2)
    
    def get_paginas_totales(self):
        return self.__paginas_totales
    
    def get_paginas_leidas(self):
        return self.__paginas_leidas
    
    def get_eventos_lectura(self):
        return self.__eventos_lectura.copy()
    
    def __str__(self):
        progreso = self.consultar_progreso()
        return (f"{super().__str__()} / Páginas: {self.__paginas_totales} / Pág.leídas: {self.__paginas_leidas} / Progreso: {progreso}%")