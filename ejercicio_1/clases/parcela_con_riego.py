from ejercicio_1.clases.parcela import Parcela
from datetime import datetime


class Parcela_con_riego(Parcela):
    def __init__(self, id_parcela, superficie_ha, cultivo_actual, 
                litros_disponibles=0, tasa_riego_l_ha=1000, umbral_min_litros=0):
        super().__init__(id_parcela, superficie_ha, cultivo_actual)
        self.__litros_disponibles = max(0, litros_disponibles)
        self.__tasa_riego_l_ha = max(0, tasa_riego_l_ha)
        self.__umbral_min_litros = max(0, umbral_min_litros)
        self.__estado_riego = "habilitado" if self.get_estado() == "activa" else "inhabilitado"
        self.__eventos_riego = []
        
    def configurar_tasa(self, l_ha):
        if l_ha <=0:
            raise ValueError ("La tasa de riego debe ser mayor a 0.")
        self.__tasa_riego_l_ha = l_ha
        self.__registrar_evento_riego("Configuración tasa", f"Tasa cambiada a {l_ha} L/ha")
        
    def configurar_umbral(self, litros):
        if litros < 0:
                raise ValueError ("EL umbral mínimo no puede ser negativo.")
        self.__umbral_min_litros = litros
        self.__registrar_evento_riego("Configuración del umbral",f"Umbral mínimo cambiado a {litros}L") 
    
    def habilitar_riego(self):
        self.__estado_riego = "habilitado"
        self.__registrar_evento_riego("Habilitar riego", "Riego habilitado")
    
    def inhabilitar_riego(self):
        self.__estado_riego = "inhabilitado"
        self.__registrar_evento_riego("Inhabilitar riego","Riego inhabilitado")
        
    
    
    def cargar_agua(self,litros):
        if litros <= 0:
            raise ValueError("Los litros de agua a cargar deben ser mayor que 0.")
        saldo_antes = self.__litros_disponibles
        self.__litros_disponibles += litros
        self.__registrar_evento_riego(
            "Carga de agua",
            f"Se cargaron {litros} L. Saldo antes: {saldo_antes} L, Saldo después: {self.__litros_disponibles}L.")
        
        
    
    
    def regar_automatico(self, modo):
        if self.get_estado() == "inactiva":
            raise ValueError ("No se puede regar una parcela inactiva.")
        if self.__estado_riego == "inhabilitado":
            raise ValueError ("El riego está inhabilitado.")
        if self.__tasa_riego_l_ha <=0:
            raise ValueError("La tasa de riego no puede ser menor o igual a 0.")
        
        
        demanda = self.get_superficie_ha() * self.__tasa_riego_l_ha 
        saldo_antes = self.__litros_disponibles
        
        if modo == "estricto":
            if saldo_antes - demanda >= self.__umbral_min_litros: 
                self.__litros_disponibles -= demanda
                self.__registrar_evento_riego( 
                    "Riego automático estricto",
                    f"Demanda: {demanda} L, saldo antes: {saldo_antes} L, saldo después: {self.__litros_disponibles} L ")
            else: 
                raise ValueError ("Litros insuficientes para riego estricto. Se mantiene el saldo mínimo.")    
        elif modo == "parcial":
            aplicados = min(demanda, saldo_antes - self.__umbral_min_litros) 
            self.__litros_disponibles -= aplicados
            self.__registrar_evento_riego( 
                    "Riego automático parcial", 
                    f"Demanda {demanda} L, litros aplicados: {aplicados} L, saldo antes: {saldo_antes} L, saldo después: {self.__litros_disponibles} L.")
        else:
            raise ValueError("Modo de riego inválido. Debe ser 'estricto' o 'parcial'.") 
        
        
    def __registrar_evento_riego(self, tipo, detalle):
        evento = {
            "fecha": datetime.now().strftime("%d/%m/%Y-%H:%M:%S"),
            "tipo": tipo,
            "detalle": detalle
        }
        self.__eventos_riego.append(evento)
        
    
    def get_litros_disponibles(self):
        return self.__litros_disponibles
    
    def get_tasa_riego_l_ha(self):
        return self.__tasa_riego_l_ha
    
    def get_umbral_min_litros(self):
        return self.__umbral_min_litros
    
    def get_estado_riego(self):
        return self.__estado_riego
    
    def get_eventos_riego(self):
        return self.__eventos_riego.copy()
        


