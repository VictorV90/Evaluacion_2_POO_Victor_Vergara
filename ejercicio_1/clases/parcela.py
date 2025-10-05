from datetime import datetime

class Parcela:
    def __init__(self,id_parcela, superficie_ha, cultivo_actual):
        if superficie_ha <= 0:
            raise ValueError("La superficie debe ser mayor a 0")
        if not cultivo_actual:
            raise ValueError("El cultivo no puede estar vacío")
        
        self.__id_parcela = id_parcela
        self.__superficie_ha = round(superficie_ha, 2)
        self.__cultivo_actual = cultivo_actual
        self.__estado = "activa"
        self.__historial = []
        
        self.__registrar_historial("creación", f"Parcela {id_parcela} creada con cultivo de {cultivo_actual}")
        
        
    
    def activar_parcela(self, motivo):
        self.__estado = "activa"
        self.__registrar_historial("Activación", motivo)
    
    
    def desactivar_parcela(self,motivo):
        self.__estado = "inactiva"
        self.__registrar_historial("Desactivación", motivo)
    
    
    
    def rectificar_superficie(self, nueva_superficie, motivo):
        if nueva_superficie <= 0:
            raise ValueError("La superficie debe ser mayor a 0.")
        anterior = self.__superficie_ha
        self.__superficie_ha = round(nueva_superficie, 2)
        self.__registrar_historial("Rectificación de superficie",f"{anterior} ha -> {nueva_superficie} ha. Motivo: {motivo}")

    
    
    
    
    def actualizar_cultivo(self, nuevo_cultivo):
        if self.__estado == "inactiva":
            raise ValueError ("No se puede actualizar cultivo de una parcela inactiva.")
        if not nuevo_cultivo:
            raise ValueError ("El cultivo no puede estar vacío.")
        anterior = self.get_cultivo_actual()
        self.__cultivo_actual = nuevo_cultivo
        self.__registrar_historial("Actualización de cultivo:",f"{anterior} -> {nuevo_cultivo}")
    
    
    
    def __registrar_historial(self, tipo, detalle):
        evento = {
            "fecha": datetime.now().strftime("%d/%m/%Y-%H:%M:%S"),
            "tipo": tipo,
            "detalle": detalle
        }
        self.__historial.append(evento)
    
    

    
    def get_id_parcela(self):
        return self.__id_parcela
    def get_superficie_ha(self):
        return self.__superficie_ha
    def get_cultivo_actual(self):
        return self.__cultivo_actual
    def get_estado(self):
        return self.__estado
    def get_historial(self):
        return self.__historial.copy()
    
    
    
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
