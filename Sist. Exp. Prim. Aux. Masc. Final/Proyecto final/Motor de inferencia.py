
# MOTOR DE INFERENCIA - FORWARD CHAINING

# 1. BASE DE CONOCIMIENTO: REGLAS SI-ENTONCES
#

reglas = [

    #PERROS 

    {"id": "RP-01", "si": ["perro", "herido", "agresivo"],
     "entonces": ["usar_proteccion"]},

    {"id": "RP-02", "si": ["perro", "herido"],
     "entonces": ["evitar_contaminacion", "ir_medico"]},

    # Paro cardiorrespiratorio
    {"id": "RP-03", "si": ["perro", "paro"],
     "entonces": ["pedir_ayuda", "revisar_via_aerea"]},

    {"id": "RP-04", "si": ["perro", "revisar_via_aerea", "obstruccion"],
     "entonces": ["despejar_via"]},

    {"id": "RP-04b", "si": ["perro", "despejar_via"],
     "entonces": ["via_despejada"]},

    {"id": "RP-04c", "si": ["perro", "revisar_via_aerea", "no_obstruccion"],
     "entonces": ["via_despejada"]},

    {"id": "RP-05", "si": ["perro", "via_despejada"],
     "entonces": ["iniciar_rcp"]},

    {"id": "RP-06", "si": ["perro", "iniciar_rcp"],
     "entonces": ["rcp_perro"]},

    {"id": "RP-07", "si": ["perro", "iniciar_rcp", "grande"],
     "entonces": ["compresiones_dos_manos"]},

    {"id": "RP-08", "si": ["perro", "iniciar_rcp", "pequeno"],
     "entonces": ["compresiones_suaves"]},

    {"id": "RP-09", "si": ["perro", "paro", "intoxicacion"],
     "entonces": ["evitar_contacto_con_veneno", "veterinario_urgente"]},

    # Asfixia
    {"id": "RP-10", "si": ["perro", "asfixia"],
     "entonces": ["buscar_objeto"]},

    {"id": "RP-11", "si": ["perro", "asfixia", "objeto_seguro", "extraible"],
     "entonces": ["quitar_objeto"]},

    {"id": "RP-12", "si": ["perro", "asfixia", "no_objeto_seguro"],
     "entonces": ["no_quitar_objeto", "veterinario_urgente"]},

    {"id": "RP-13", "si": ["perro", "asfixia", "no_extraible"],
     "entonces": ["veterinario_urgente"]},

    # Hemorragias y heridas
    {"id": "RP-14", "si": ["perro", "hemorragia"],
     "entonces": ["contener_sangrado", "evitar_contaminacion", "ir_medico"]},

    {"id": "RP-15", "si": ["perro", "hemorragia", "abundante"],
     "entonces": ["veterinario_urgente"]},

    # Fracturas y quemaduras
    {"id": "RP-16", "si": ["perro", "fractura"],
     "entonces": ["inmovilizar", "ir_medico"]},

    {"id": "RP-17", "si": ["perro", "quemadura"],
     "entonces": ["enfriar_quemadura", "ir_medico"]},

    # Intoxicaciones y accidentes
    {"id": "RP-18", "si": ["perro", "intoxicacion"],
     "entonces": ["localizar_veneno", "no_medicina_humana",
                  "veterinario_urgente"]},

    {"id": "RP-19", "si": ["perro", "picadura"],
     "entonces": ["identificar_insecto", "ir_medico"]},

    {"id": "RP-20", "si": ["perro", "calor"],
     "entonces": ["golpe_de_calor", "veterinario_urgente"]},

    {"id": "RP-21", "si": ["perro", "quimico"],
     "entonces": ["evitar_contacto_con_quimico", "veterinario_urgente"]},

    {"id": "RP-22", "si": ["perro", "electrocucion"],
     "entonces": ["cortar_corriente", "no_mojar", "veterinario_urgente"]},

    {"id": "RP-23", "si": ["perro", "cachorro"],
     "entonces": ["mantener_caliente"]},

    {"id": "RP-24", "si": ["perro", "cachorro", "hipoglucemia"],
     "entonces": ["veterinario_urgente"]},


    # ======================== GATOS ========================

    {"id": "RG-01", "si": ["gato", "herido"],
     "entonces": ["mantener_calma", "trasladar_gato"]},

    {"id": "RG-02", "si": ["gato", "herido", "agresivo"],
     "entonces": ["toalla_y_guantes"]},

    # Hemorragias
    {"id": "RG-03", "si": ["gato", "hemorragia"],
     "entonces": ["presion_10_min", "no_ligadura",
                  "evitar_contaminacion", "ir_medico"]},

    {"id": "RG-04", "si": ["gato", "hemorragia", "resiste"],
     "entonces": ["pedir_ayuda"]},

    {"id": "RG-05", "si": ["gato", "herida"],
     "entonces": ["evitar_contaminacion", "ir_medico"]},

    # Intoxicaciones
    {"id": "RG-06", "si": ["gato", "intoxicacion"],
     "entonces": ["localizar_veneno", "llevar_etiqueta",
                  "no_medicina_humana", "veterinario_urgente"]},

    {"id": "RG-07", "si": ["gato", "intoxicacion", "planta"],
     "entonces": ["nombre_planta"]},

    # Picaduras
    {"id": "RG-08", "si": ["gato", "picadura"],
     "entonces": ["identificar_insecto", "ir_medico"]},

    # Paro cardiorrespiratorio
    {"id": "RG-09", "si": ["gato", "paro"],
     "entonces": ["pedir_ayuda", "revisar_via_aerea"]},

    {"id": "RG-10", "si": ["gato", "revisar_via_aerea", "obstruccion"],
     "entonces": ["despejar_via"]},

    {"id": "RG-11", "si": ["gato", "revisar_via_aerea", "no_obstruccion"],
     "entonces": ["via_despejada"]},

    {"id": "RG-12", "si": ["gato", "via_despejada"],
     "entonces": ["iniciar_rcp"]},

    {"id": "RG-13", "si": ["gato", "iniciar_rcp"],
     "entonces": ["rcp_gato"]},

    {"id": "RG-14", "si": ["gato", "paro", "intoxicacion"],
     "entonces": ["evitar_contacto_con_veneno", "veterinario_urgente"]},

    # Asfixia
    {"id": "RG-15", "si": ["gato", "asfixia"],
     "entonces": ["buscar_objeto"]},

    {"id": "RG-16", "si": ["gato", "asfixia", "objeto_seguro", "extraible"],
     "entonces": ["quitar_objeto"]},

    {"id": "RG-17", "si": ["gato", "asfixia", "no_objeto_seguro"],
     "entonces": ["no_quitar_objeto", "veterinario_urgente"]},

    {"id": "RG-18", "si": ["gato", "asfixia", "no_extraible"],
     "entonces": ["veterinario_urgente"]},

    # Fracturas y accidentes
    {"id": "RG-19", "si": ["gato", "fractura"],
     "entonces": ["inmovilizar", "ir_medico"]},

    {"id": "RG-20", "si": ["gato", "calor"],
     "entonces": ["golpe_de_calor", "veterinario_urgente"]},

    {"id": "RG-21", "si": ["gato", "quimico"],
     "entonces": ["evitar_contacto_con_quimico", "veterinario_urgente"]},

    {"id": "RG-22", "si": ["gato", "electrocucion"],
     "entonces": ["cortar_corriente", "no_mojar", "veterinario_urgente"]},

    # Problemas urinarios
    {"id": "RG-23", "si": ["gato", "urinario", "no_puede_orinar"],
     "entonces": ["medico_inmediato"]},

    # Gatitos
    {"id": "RG-24", "si": ["gato", "cachorro"],
     "entonces": ["mantener_caliente"]},

    {"id": "RG-25", "si": ["gato", "cachorro", "hipoglucemia"],
     "entonces": ["veterinario_urgente"]},
]



# 2. BASE DE ACCIONES


acciones = {

    "usar_proteccion":
        "Proceder con precaución y utilizar protección para evitar mordeduras.",

    "pedir_ayuda":
        "Pedir ayuda a la persona más cercana y contactar al veterinario.",

    "revisar_via_aerea":
        "Evaluar la respiración y revisar si existe una obstrucción visible.",

    "despejar_via":
        "Retirar únicamente un objeto visible y accesible, sin empujarlo hacia adentro. No introducir los dedos a ciegas.",

    "via_despejada":
        "Se identificó que la vía aérea está despejada.",

    "iniciar_rcp":
        "Solicitar instrucciones veterinarias inmediatas para realizar RCP si corresponde.",

    "rcp_perro":
        "Emergencia: contactar al veterinario y seguir sus instrucciones de RCP. No retrasar la atención de urgencia.",

    "rcp_gato":
        "Emergencia: contactar al veterinario y seguir sus instrucciones de RCP. No retrasar la atención de urgencia.",

    "compresiones_dos_manos":
        "La técnica de compresiones debe adaptarse al tamaño del perro. Seguir instrucciones profesionales.",

    "compresiones_suaves":
        "La fuerza de las compresiones debe adaptarse al tamaño del perro. Seguir instrucciones profesionales.",

    "buscar_objeto":
        "Revisar si hay un objeto visible que obstruya la respiración. No introducir los dedos a ciegas.",

    "quitar_objeto":
        "Retirar cuidadosamente el objeto solo si es visible y puede extraerse sin riesgo.",

    "no_quitar_objeto":
        "No intentar retirar el objeto si no es visible o no puede extraerse de forma segura.",

    "contener_sangrado":
        "Aplicar presión directa con una gasa o paño limpio sobre la herida.",

    "presion_10_min":
        "Aplicar presión directa y continua con una gasa o paño limpio. Buscar atención urgente si no se detiene.",

    "no_ligadura":
        "No colocar ligaduras ni torniquetes improvisados.",

    "evitar_contaminacion":
        "Evitar que la herida entre en contacto con suciedad u otros contaminantes.",

    "ir_medico":
        "Acudir al médico veterinario más cercano.",

    "inmovilizar":
        "Limitar el movimiento de la mascota. No intentar alinear ni acomodar los huesos.",

    "enfriar_quemadura":
        "Enfriar con agua corriente fresca durante 10 a 20 minutos. No aplicar hielo ni cremas.",

    "localizar_veneno":
        "Identificar qué sustancia pudo haber ingerido o tocado la mascota.",

    "llevar_etiqueta":
        "Llevar el envase, etiqueta o fotografía del producto al veterinario.",

    "no_medicina_humana":
        "No administrar medicamentos de uso humano.",

    "evitar_contacto_con_veneno":
        "Evitar el contacto directo con la sustancia tóxica y buscar ayuda veterinaria.",

    "nombre_planta":
        "Identificar la planta y llevar una fotografía o muestra al veterinario.",

    "identificar_insecto":
        "Intentar identificar el insecto sin tocarlo directamente.",

    "golpe_de_calor":
        "Llevar a la mascota a un lugar fresco y ventilado. Enfriarla con agua fresca, no helada, mientras se traslada a urgencias.",

    "evitar_contacto_con_quimico":
        "Evitar el contacto directo con el producto químico y consultar al veterinario sobre la descontaminación.",

    "cortar_corriente":
        "Desconectar la electricidad desde una fuente segura antes de acercarse a la mascota.",

    "no_mojar":
        "No utilizar agua mientras exista riesgo eléctrico. Primero desconectar la corriente.",

    "mantener_caliente":
        "Mantener al cachorro o gatito en un ambiente cálido, seco y seguro.",

    "mantener_calma":
        "Mantener la calma y evitar movimientos bruscos porque el gato puede estar asustado.",

    "trasladar_gato":
        "Acercarse despacio y trasladar al gato en un transportín acolchado, evitando manipular las zonas lesionadas.",

    "toalla_y_guantes":
        "Utilizar una toalla gruesa y protección adecuada para evitar mordeduras y arañazos.",

    "veterinario_urgente":
        "Llevar inmediatamente a la mascota a un hospital o clínica veterinaria de urgencias.",

    "medico_inmediato":
        "Si el gato intenta orinar y no puede, puede tratarse de una obstrucción urinaria. Es una emergencia veterinaria.",
}



# 3. PREGUNTAS DEL SISTEMA


preguntas = [

    # Comportamiento
    ("ambos", "herido",
     "¿La mascota está agresiva?",
     "agresivo", "no_agresivo"),

    # Paro
    ("ambos", "paro",
     "¿Hay algo obstruyendo la vía aérea?",
     "obstruccion", "no_obstruccion"),

    ("ambos", "paro",
     "¿Se sospecha de intoxicación?",
     "intoxicacion", "no_intoxicacion"),

    ("perro", "paro",
     "¿El perro es grande?",
     "grande", "pequeno"),

    # Asfixia
    ("ambos", "asfixia",
     "¿El objeto es visible y se puede retirar de forma segura?",
     "objeto_seguro", "no_objeto_seguro"),

    ("ambos", "asfixia",
     "¿El objeto se puede extraer sin empujarlo hacia adentro?",
     "extraible", "no_extraible"),

    # Hemorragia
    ("perro", "hemorragia",
     "¿El sangrado es abundante y no se detiene?",
     "abundante", "no_abundante"),

    ("gato", "hemorragia",
     "¿El gato se resiste a la manipulación?",
     "resiste", "no_resiste"),

    # Intoxicación
    ("gato", "intoxicacion",
     "¿La intoxicación pudo ser causada por una planta?",
     "planta", "no_planta"),

    # Hipoglucemia
    ("ambos", "cachorro",
     "¿Se sospecha de hipoglucemia?",
     "hipoglucemia", "no_hipoglucemia"),

    # Problemas urinarios
    ("gato", "urinario",
     "¿El gato intenta orinar pero no puede?",
     "no_puede_orinar", "puede_orinar"),
]


# 4. MOTOR DE INFERENCIA - ENCADENAMIENTO HACIA ADELANTE


def motor_inferencia(hechos_iniciales):

    hechos = set(hechos_iniciales)
    reglas_activadas = []
    acciones_mostradas = set()

    cambio = True

    print("\n======================================")
    print("       RESULTADOS DEL SISTEMA")
    print("======================================")

    # Continúa mientras existan nuevas conclusiones
    while cambio:

        cambio = False

        for regla in reglas:

            identificador = regla["id"]

            # Evitar ejecutar una regla dos veces
            if identificador in reglas_activadas:
                continue

            # Comprobar si todos los hechos de la regla existen
            if all(hecho in hechos for hecho in regla["si"]):

                reglas_activadas.append(identificador)

                print(f"\nRegla activada: {identificador}")

                # Agregar las nuevas conclusiones
                for nuevo_hecho in regla["entonces"]:

                    if nuevo_hecho not in hechos:

                        hechos.add(nuevo_hecho)
                        cambio = True

                    # Mostrar acciones una sola vez
                    if nuevo_hecho in acciones:
                        if nuevo_hecho not in acciones_mostradas:

                            print("\nAcción:")
                            print(acciones[nuevo_hecho])

                            acciones_mostradas.add(nuevo_hecho)

    print("\n======================================")
    print("       FIN DE LA INFERENCIA")
    print("======================================")

    if not reglas_activadas:
        print("No se encontraron reglas aplicables.")
        print("Se recomienda consultar a un médico veterinario.")

    print("\nReglas activadas:")
    if reglas_activadas:
        for regla in reglas_activadas:
            print("-", regla)

    return hechos, reglas_activadas


# 5. FUNCIÓN PARA REALIZAR PREGUNTAS

def realizar_preguntas(mascota, situacion):

    hechos = [mascota, situacion]

    for pregunta in preguntas:

        tipo_mascota, tipo_situacion, texto, hecho_si, hecho_no = pregunta

        # Comprobar si la pregunta corresponde a la mascota
        if tipo_mascota not in [mascota, "ambos"]:
            continue

        # Comprobar si corresponde a la situación
        if tipo_situacion != situacion:
            continue

        while True:

            respuesta = input("\n" + texto + " (s/n): ").strip().lower()

            if respuesta in ["s", "si", "sí"]:
                hechos.append(hecho_si)
                break

            elif respuesta in ["n", "no"]:
                hechos.append(hecho_no)
                break

            else:
                print("Respuesta incorrecta. Escribe s o n.")

    return hechos



# 6. MENÚ PRINCIPAL

def menu_principal():

    while True:

        print("\n======================================")
        print("  PRIMEROS AUXILIOS PARA MASCOTAS")
        print("======================================")

        print("1. Perro")
        print("2. Gato")
        print("3. Salir")

        opcion = input("\nSelecciona una opción: ").strip()

        if opcion == "3":
            print("\nGracias por utilizar el sistema.")
            break

        elif opcion == "1":
            mascota = "perro"

        elif opcion == "2":
            mascota = "gato"

        else:
            print("Opción incorrecta.")
            continue

        print("\nSelecciona la situación:")
        print("1. Herida")
        print("2. Paro cardiorrespiratorio")
        print("3. Asfixia")
        print("4. Hemorragia")
        print("5. Fractura")
        print("6. Quemadura")
        print("7. Intoxicación")
        print("8. Picadura")
        print("9. Golpe de calor")
        print("10. Contacto con químicos")
        print("11. Electrocución")
        print("12. Cachorro o gatito")
        print("13. Problema urinario (solo gato)")

        opcion_situacion = input("\nSelecciona una situación: ").strip()

        situaciones = {
            "1": "herido",
            "2": "paro",
            "3": "asfixia",
            "4": "hemorragia",
            "5": "fractura",
            "6": "quemadura",
            "7": "intoxicacion",
            "8": "picadura",
            "9": "calor",
            "10": "quimico",
            "11": "electrocucion",
            "12": "cachorro",
            "13": "urinario"
        }

        if opcion_situacion not in situaciones:
            print("Situación incorrecta.")
            continue

        situacion = situaciones[opcion_situacion]

        if situacion == "urinario" and mascota != "gato":
            print("Esta situación solamente está disponible para gatos.")
            continue

        # Obtener los hechos mediante las preguntas
        hechos = realizar_preguntas(mascota, situacion)

        # Ejecutar el motor
        motor_inferencia(hechos)

        input("\nPresiona ENTER para regresar al menú...")



# 7. EJECUTAR PROGRAMA

def validar_base_conocimiento():
    """Comprrobar que las reglas tengan identificadores únicos y acciones existentes."""
    identificadores = [regla["id"] for regla in reglas]

    if len(identificadores) != len(set(identificadores)):
        raise ValueError("Hay identificadores de reglas repetidos.")

    acciones_faltantes = sorted({
        hecho
        for regla in reglas
        for hecho in regla["entonces"]
        if hecho not in acciones
    })

    if acciones_faltantes:
        raise ValueError(
            "Faltan textos para estas acciones: " + ", ".join(acciones_faltantes)
        )

    return True


if __name__ == "__main__":
    validar_base_conocimiento()
    menu_principal()
