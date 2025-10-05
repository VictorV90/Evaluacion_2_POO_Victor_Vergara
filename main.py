#Pruebas de ejecución de código.


# Ejercicio 1 — Gestión de parcelas con riego automatizado


print() # Espacio después del título
# Solo se importa la clase hija "Parcela_con_riego".
from ejercicio_1.clases.parcela_con_riego import Parcela_con_riego

#Criterios de aceptación:
print("---Ejercicio 1:")
print() # Espacio después del título

# 1.1. Crear parcela 10.50 ha, cultivo = "Trigo", estado = activa
parcela = Parcela_con_riego(id_parcela=1, superficie_ha=10.50, cultivo_actual="Trigo")
print(f"Parcela creada: {parcela.get_cultivo_actual()}, {parcela.get_superficie_ha()} ha, estado: {parcela.get_estado()}")

# 1.2. Actualizar cultivo a "Maíz" y registrar en historial
parcela.actualizar_cultivo("Maíz")
print("Cultivo actualizado a:", parcela.get_cultivo_actual())

# 1.3. Asociar riego: tasa = 1500 L/ha, umbral = 2000 L; cargar 20000 L de agua
parcela.configurar_tasa(1500)
parcela.configurar_umbral(2000)
parcela.cargar_agua(20000)
print(f"Agua disponible: {parcela.get_litros_disponibles()} L")

# 1.4. Riego automático estricto: demanda = 10.50 * 1500 = 15750 L; saldo final 2250 L
parcela.regar_automatico("estricto")
print(f"Agua tras riego estricto: {parcela.get_litros_disponibles()} L")

# 1.5. Desactivar parcela e intentar regar automático (debe generar error)
parcela.desactivar_parcela("Mantenimiento")
print("Parcela desactivada:", parcela.get_estado())
try:
    parcela.regar_automatico("estricto")
except ValueError as e:
    print("Error al regar parcela desactivada:", e)

# 1.6. Riego automático parcial: con saldo 3000 L, demanda 15750 L, umbral 2000 L
# Se ajustan las cantidades para simular la condición solicitada.
parcela = Parcela_con_riego(id_parcela=2, superficie_ha=10.50, cultivo_actual="Trigo",
                            litros_disponibles=3000, tasa_riego_l_ha=1500, umbral_min_litros=2000)
parcela.regar_automatico("parcial")
print(f"Litros disponibles tras riego parcial: {parcela.get_litros_disponibles()} L")

# 1.7. Intentar fijar litros_disponibles directamente → no permitido (atributo privado)
try:
    parcela.__litros_disponibles = 50000
except AttributeError as e:
    print("Error al intentar modificar litros directamente:", e)
print(f"Agua disponible tras intento de acceso directo: {parcela.get_litros_disponibles()} L")

# 1.8. Imprimir historial de operaciones y eventos de riego
print("\nHistorial de cambios de parcela:")
for evento in parcela.get_historial():
    print(evento)

print("\nEventos de riego:")
for evento in parcela.get_eventos_riego():
    print(evento)

print("\n" * 3) # Separador de 3 espacios



##################################################################################################


# Ejercicio 2 - club de lectura


print() # Espacio después del título
from ejercicio_2.clases.publicacion import Publicacion
from ejercicio_2.clases.libro import Libro

print("---Ejercicio 2:")
print() # Espacio después del título

# 2.1. Crear publicación "Don Quijote" con año 1605. (Criterio 1)
# 2.2. Intentar crear publicación con año 1400 → rechazo. (Criterio 2)
try:
    publicacion_valida = Publicacion(id_publicacion=1, titulo="Don Quijote", anio=1605)
    print(f"\n1. Publicación creada: {publicacion_valida}")
except ValueError as e:
    print(f"\n1. Error en creación válida: {e}")

try:
    print("\n2. Intentando crear publicación con año 1400...")
    Publicacion(id_publicacion=2, titulo="Incunable Antiguo", anio=1400)
except ValueError as e:
    print(f"2. Rechazo esperado (Año inválido): {e}")

# 2.3. Crear libro "Cien años de soledad" con 500 páginas. (Criterio 3 - Parte 1)
# 2.4. leer(120) → paginas_leidas = 120, progreso = 24%. (Criterio 3 - Parte 2)
try:
    libro1 = Libro(id_publicacion=3, titulo="Cien años de soledad", anio=1960, paginas_totales=500)
    print(f"\n3. Libro creado: {libro1}")

    libro1.leer(120)
    progreso_actual = libro1.consultar_progreso()
    print(f"4. Lectura de 120 pág. Progreso: {progreso_actual}%. (Esperado 24.0%)")
except ValueError as e:
    print(f"\nError en creación o lectura: {e}")

# 2.5. leer(400) → rechazo, no puede superar total. (Criterio 3 - Parte 3)
try:
    print("\n5. Intentando leer 400 páginas (debe fallar)...")
    libro1.leer(400)
except ValueError as e:
    print(f"5. Rechazo esperado (Exceso de lectura): {e}")

# 2.6. consultar_progreso() muestra porcentaje redondeado. (Criterio 4)
progreso = libro1.consultar_progreso()
print(f"\n6. Progreso actual: {progreso}%. (Valor redondeado verificado).")

# 2.7. actualizar_anio(1967) en el libro → cambio válido, queda en historial_eventos. (Criterios 5 y 6)
try:
    libro1.actualizar_anio(1967)
    print(f"\n7. Año actualizado a: {libro1.get_anio()}. Evento registrado en historial general.")
except ValueError as e:
    print(f"7. Error al actualizar año: {e}")

# 2.8. Todo intento de alterar paginas_leidas o paginas_totales directamente debe ser imposible. (Criterio 7)
try:
    libro1.__paginas_leidas = 50000
except AttributeError as e:
    print(f"\n8. Error al intentar modificar páginas directamente: {e}")
print(f"Páginas leídas tras intento de acceso directo: {libro1.get_paginas_leidas()} (Sigue en 120).")

# 2.9. Imprimir historial de operaciones y eventos de lectura. (Criterio 8)
print("\n9. Historial de cambios:")

print("\n--- Historial General (Heredado de Publicacion) ---")
for evento in libro1.get_historial_eventos():
    print(f" - {evento['fecha']} | Tipo: {evento['tipo']} | Campo: {evento['campo']} | Detalle: {evento['valor_nuevo']}")

print("\n--- Eventos de Lectura (Propio de Libro) ---")
for evento in libro1.get_eventos_lectura():
    print(f" - {evento['fecha']} | Accion: {evento['accion']} | Pág. Registradas: {evento['paginas_registradas']} | Acumulado: {evento['acumulado']}")


print("\n" * 3) # Separador de 3 espacios


#################################################################################################################################


# Ejercicio 3 - registro de actividades físicas.


print() # Espacio después del título
from ejercicio_3.clases.actividad import Actividad
from ejercicio_3.clases.carrera import Carrera

print("---Ejercicio 3:")
print() # Espacio después del título

# 3.1. Crear actividad "Yoga" con duración 60 min.
try:
    actividad_yoga = Actividad(nombre_act="Yoga", duracion_min=60)
    print(f"1. Actividad creada: {actividad_yoga}")
except ValueError as e:
    print (f"1. Error en creación válida: {e}")

# 3.2. Intentar crear actividad con duración 0 min -> rechazo.
try:
    print("\n2. Intentando crear actividad con duración 0")
    actividad_invalida = Actividad(nombre_act="Cardio", duracion_min=0)
except ValueError as e:
    print(f"2. Rechazo esperado (Duración inválida): {e}")

# 3.3. Crear carrera de 10 km en 50 min.
try:
    carrera_10km = Carrera(nombre_act = "Running vespertino", duracion_min=50, distancia_km=10.0)
    print(f"\n3. Carrera creada: {carrera_10km}")
except ValueError as e:
    print(f"\n3. Error en creación de carrera: {e}")

# 3.4. calcular ritmo() devuelve 5 min/km.
ritmo = carrera_10km.calcular_ritmo()
if ritmo == 5.0:
    print (f"\n4. El ritmo calculado es {ritmo} min/km. (correcto)")
else:
    print(f"\n4. El ritmo esperado era 5.0, pero se calculó {ritmo}.")

# 3.5. Intentar registrar distancia -3 km -> rechazo
try:
    print("\n5. Intentando actualizar distancia a -3 km (debe fallar)")
    carrera_10km.actualizar_distancia(-3.0)
except ValueError as e:
    print(f"5. Rechazo esperado (Distancia inválida): {e}")

# 3.6. Actualizar duración de carrera a 55 min → cambio válido, queda en historial_eventos.
try:
    carrera_10km.actualizar_duracion(55)
    print(f"\n6. Duración actualizada. Nuevo estado: {carrera_10km}")
except ValueError as e:
    print(f"6. Error al actualizar duración: {e}")

# 3.7. Todo intento de alterar distancia_km directamente debe ser imposible.
try:
    carrera_10km.__distancia_km = 999
except AttributeError as e:
    print(f"\n7. Error al intentar modificar distancia directamente: {e}")
print(f"Distancia tras intento de acceso directo {carrera_10km.get_distancia_km()} km.(sigue en 10.0).")

print("\n" * 3) # Separador de 3 espacios


######################################################################################################################


# Ejercicio 4 - Parque de estacionamiento.


print() # Espacio después del título
from ejercicio_4.clases.vehiculo import Vehiculo
from ejercicio_4.clases.auto import Auto

print("---Ejercicio 4:")
print() # Espacio después del título

# 4.1. Crear un vehículo base y verificar su estado inicial.
print("1. Creando un Vehículo base...")
try:
    vehiculo_base = Vehiculo(patente="BCDE-34", peso_kg=1300.0, usuario="admin")
    print(f" Vehículo creado. Estado: {vehiculo_base.get_estado().upper()}")
except Exception as e:
    print(f" Fallo: {e}")

# 4.2. Inhabilitar el vehículo y verificar el cambio de estado.
print("\n2. Inhabilitando el Vehículo...")
try:
    vehiculo_base.inhabilitar("Revisión técnica", "supervisor")
    print(f"Estado actual: {vehiculo_base.get_estado().upper()}")
except Exception as e:
    print(f" Fallo: {e}")

# 4.3. Intentar actualizar el peso de un vehículo inhabilitado (debe fallar).
print("\n3. Intentando operación en vehículo inhabilitado...")
try:
    vehiculo_base.actualizar_peso(1350.0, "operario")
except PermissionError as e:
    print(f"Se rechazó la operación correctamente. Error: {e}")

# 4.4. Habilitar el vehículo nuevamente.
print("\n4. Habilitando el Vehículo nuevamente...")
try:
    vehiculo_base.habilitar("Revisión OK", "supervisor")
    print(f"Estado actual: {vehiculo_base.get_estado().upper()}")
except Exception as e:
    print(f" Fallo: {e}")

# 4.5. Crear un Auto (clase hija) de 4 asientos.
print("\n5. Creando un Auto de 4 asientos...")
try:
    auto_deportivo = Auto(patente="FGHI-56", peso_kg=1600.0, usuario="ventas", asientos_totales=4)
    print(f"Auto creado con {auto_deportivo.get_asientos_totales()} asientos. Ocupantes: {auto_deportivo.get_ocupantes_actuales()}")
except Exception as e:
    print(f" Fallo: {e}")

# 4.6. Subir 3 personas al auto.
print("\n6. Subiendo 3 personas al auto...")
try:
    auto_deportivo.subir_personas(3, "conductor")
    print(f" Ocupantes actuales: {auto_deportivo.get_ocupantes_actuales()}")
except Exception as e:
    print(f" Fallo: {e}")

# 4.7. Intentar subir 2 personas más (supera la capacidad, debe fallar).
print("\n7. Intentando exceder la capacidad de asientos...")
try:
    auto_deportivo.subir_personas(2, "conductor")
except ValueError as e:
    print(f"Se rechazó por exceso de capacidad. Error: {e}")

# 4.8. Bajar 2 personas y luego vaciar el auto.
print("\n8. Bajando personas y vaciando el auto...")
try:
    auto_deportivo.bajar_personas(2, "conductor")
    print(f" Situación 1: Bajan 2. Ocupantes actuales: {auto_deportivo.get_ocupantes_actuales()}") # Queda 1
    auto_deportivo.vaciar_auto("Fin de viaje", "conductor")
    print(f" Situación 2: Se vacía. Ocupantes actuales: {auto_deportivo.get_ocupantes_actuales()}") # Queda 0
except Exception as e:
    print(f" Fallo: {e}")

# 4.9. Reconfigurar asientos a 5.
print("\n9. Reconfigurando asientos a 5...")
try:
    auto_deportivo.reconfigurar_asientos(5, "Modificación taller", "mecánico")
    print(f" Nuevo total de asientos: {auto_deportivo.get_asientos_totales()}")
except Exception as e:
    print(f" Fallo: {e}")

# 4.10. Imprimir los dos historiales del Auto para verificar la separación de eventos.
print("\n10. Verificando historiales separados del Auto...")
print("\n Historial General (Heredado de Vehiculo) ")
for evento in auto_deportivo.get_historial_eventos():
    fecha_formateada = evento['fecha'].strftime('%d/%m/%Y %H:%M:%S')
    print(f" - {fecha_formateada} | Usuario: {evento['usuario']} | Tipo: {evento['tipo']} | Detalle: {evento['detalle']}")

print("\n Eventos de Ocupación ")
for evento in auto_deportivo.get_eventos_ocupacion():
    fecha_formateada = evento['fecha'].strftime('%d/%m/%Y %H:%M:%S')
    print(f" - {fecha_formateada} | Acción: {evento['accion']} | Detalle: {evento['detalle']}")
    


print("\n" * 3) # Separador de 3 espacios


######################################################################################################################


# Ejercicio 5 - Catálogo de Planetas


print() # Espacio después del título
from ejercicio_5.clases.cuerpo_celeste import CuerpoCeleste
from ejercicio_5.clases.planeta import Planeta

print("---Ejercicio 5:")
print() # Espacio después del título

# 5.1. Crear cuerpo celeste "Estrella X" con masa 2 × 10^30 kg.
print("1. Creando cuerpo celeste 'Estrella X'...")
try:
    estrella_x = CuerpoCeleste(nombre="Estrella X", masa_kg=2e30)
    print(f"   '{estrella_x.get_nombre()}' creado con masa {estrella_x.get_masa_kg()} kg.")
except Exception as e:
    print(f"   Fallo en la creación: {e}")

# 5.2. Crear planeta "Tierra".
print("\n2. Creando el planeta 'Tierra'...")
try:
    tierra = Planeta(nombre="Tierra", masa_kg=5.97e24, radio_km=6371, distancia_sol_km=149600000)
    print(f"   Planeta '{tierra.get_nombre()}' creado.")
except Exception as e:
    print(f"   Fallo en la creación: {e}")

# 5.3. Crear planeta "Marte".
print("\n3. Creando el planeta 'Marte'...")
try:
    marte = Planeta(nombre="Marte", masa_kg=6.42e23, radio_km=3389, distancia_sol_km=227900000)
    print(f"   Planeta '{marte.get_nombre()}' creado.")
except Exception as e:
    print(f"   Fallo en la creación: {e}")

# 5.4. calcular_densidad() en Tierra devuelve un valor aproximado.
print("\n4. Calculando la densidad de la Tierra...")
try:
    densidad_tierra = tierra.calcular_densidad()
    print(f"   Densidad calculada de la Tierra: {densidad_tierra:.2f} kg/km³.")
except Exception as e:
    print(f"   Fallo en el cálculo: {e}")

# 5.5. comparar_distancia(Tierra, Marte) devuelve que Tierra está más cerca.
print("\n5. Comparando distancia al sol (Tierra vs. Marte)...")
try:
    comparacion = tierra.comparar_distancia(marte)
    print(f"   Resultado de la comparación: {comparacion}")
except Exception as e:
    print(f"   Fallo en la comparación: {e}")

# 5.6. Intentar crear planeta con radio 0 (debe ser rechazado).
print("\n6. Intentando crear planeta con radio 0 (debe fallar)...")
try:
    Planeta("Planeta Inválido", 1e22, 0, 100000)
except ValueError as e:
    print(f"   Creación rechazada correctamente. Error: {e}")

# 5.7. Actualizar masa de Marte y verificar el historial.
print("\n7. Actualizando masa de Marte y verificando historial...")
try:
    masa_anterior = marte.get_masa_kg()
    marte.actualizar_masa(6.50e23)
    print(f"   Masa de Marte actualizada de {masa_anterior} a {marte.get_masa_kg()} kg.")
    
    print("   Verificando historial de Marte:")
    # Imprimimos el último evento para confirmar
    ultimo_evento = marte.get_historial_eventos()[-1]
    print(f"     -> Último evento: {ultimo_evento['detalle']}")
except Exception as e:
    print(f"   Fallo al actualizar: {e}")


# 5.8. Verificando encapsulamiento de 'radio_km' (debe fallar).
print("\n8. Verificando encapsulamiento de 'radio_km'...")
print(f"   Valor del radio antes: {marte.get_radio_km()} km.")

# Intentamos modificar el atributo directamente.
marte.__radio_km = 99999
print("   Se intentó ejecutar: marte.__radio_km = 99999")

# Leemos el valor real usando el método getter para comprobar.
valor_despues = marte.get_radio_km()
print(f"   Valor del radio después (leído con el getter): {valor_despues} km.")

# Verificamos si el valor real cambió.
if valor_despues != 99999:
    print("\n   --> Prueba de encapsulamiento superada: El valor interno está protegido y no fue modificado.")
else:
    print("\n   --> Prueba de encapsulamiento fallida: El valor interno fue modificado.")