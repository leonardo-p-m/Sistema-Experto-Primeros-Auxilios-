import random

import tkinter as tk

from tkinter import ttk, filedialog

from datetime import datetime

from fractions import Fraction

from pathlib import Path

from PIL import Image, ImageTk


# 1. COLORES, TAMAÑOS Y DATOS GENERALES

COLOR_FONDO = "#fffaf5"

COLOR_MARCO = "#8b5e3c"

COLOR_TEXTO = "#48352a"

COLOR_BOTON = "#f4e4d8"

COLOR_BOTON_ACTIVO = "#e8cadf"

COLOR_URGENTE = "#d62a1b"

COLOR_BIEN = "#bfe3b4"

COLOR_MAL = "#f2b8b5"



TAMANO_IMAGEN = 200          # pantalla de inicio (Perro y Gato)

TAMANO_IMAGEN_CHICA = 110    # pantalla de situaciones




ARCHIVO_FONDO = "fondos.png"

TAMANO_FONDO = 1000          # tamaño en píxeles del lado de la imagen de fondo



ANCHO_BOTON_PROBLEMA = 26    # ancho en letras

ALTO_BOTON_PROBLEMA = 3      # alto (relleno vertical)

LETRA_BOTON_PROBLEMA = 12    # tamaño de la letra



# Carpeta donde está guardado este archivo .py

CARPETA = Path(__file__).resolve().parent



# Archivo donde se guarda el veterinario de la persona

ARCHIVO_VET = CARPETA / "mi_veterinario.txt"



MASCOTAS = {

    "Perro": {"imagen": "perro.png"},

    "Gato": {"imagen": "gato.png"},

}



# Botones de situaciones: (texto del botón, hecho que usan las reglas).

SITUACIONES = {

    "Perro": [

        ("Herida", "herido"),

        ("Hemorragia", "hemorragia"),

        ("Quemadura", "quemadura"),

        ("Asfixia", "asfixia"),

        ("Intoxicación", "intoxicacion"),

        ("Golpe de calor", "calor"),

        ("Fractura", "fractura"),

        ("Picadura de insecto", "picadura"),

        ("Paro cardiorrespiratorio", "paro"),

        ("Químicos (piel u ojos)", "quimico"),

        ("Electrocución", "electrocucion"),

        ("Cachorro débil o frío", "cachorro"),

    ],

    "Gato": [

        ("Herida", "herido"),

        ("Hemorragia", "hemorragia"),

        ("Quemadura", "quemadura"),

        ("Fractura", "fractura"),

        ("Intoxicación", "intoxicacion"),

        ("Picadura de insecto", "picadura"),

        ("Golpe de calor", "calor"),

        ("Asfixia", "asfixia"),

        ("Paro cardiorrespiratorio", "paro"),

        ("Químicos (piel u ojos)", "quimico"),

        ("Electrocución", "electrocucion"),

        ("Problema urinario", "urinario"),

        ("Gatito débil o frío", "cachorro"),

    ],

}



# ---------- Datos para las funciones extra ----------



# Metrónomo de RCP (puedes cambiar el ritmo aquí)

RITMO_RCP = 120                          # compresiones por minuto

MS_POR_LATIDO = 60000 // RITMO_RCP       # milisegundos entre compresiones

LATIDOS_VENTILACION = RITMO_RCP // 10    # una respiración cada 6 segundos

LATIDOS_CICLO = RITMO_RCP * 2            # un ciclo dura 2 minutos



# Rango normal de temperatura (°C)

TEMP_MIN = 37.5

TEMP_MAX = 39.5





# Preguntas del quiz: (pregunta, opciones, número de la correcta, explicación)

PREGUNTAS_QUIZ = [

    ("¿Puedes darle a tu mascota medicamentos de uso humano?",

     ["Sí, si es una dosis pequeña", "No, pueden ser venenosos", "Sí, si es paracetamol"],

     1, "Los medicamentos de uso humano pueden ser venenosos para las mascotas."),



    ("Tu mascota sangra mucho. ¿Qué haces?",

     ["Presión directa con gasa o paño limpio", "Una ligadura bien apretada", "Dejar que se le pase solo"],

     0, "Se aplica presión directa. No se deben hacer ligaduras ni torniquetes improvisados."),



    ("Tu mascota se quemó. ¿Qué haces?",

     ["Ponerle crema o ungüento", "Enfriar con agua corriente fresca", "Ponerle hielo directo"],

     1, "Se enfría con agua corriente fresca. No se aplican hielo ni cremas."),



    ("Tu mascota recibió una descarga eléctrica. ¿Qué haces primero?",

     ["Tocarla para separarla", "Mojarla con agua", "Cortar la corriente desde una fuente segura"],

     2, "Primero hay que desconectar la electricidad, si no tú también corres peligro."),



    ("Tu mascota tiene una fractura. ¿Qué haces?",

     ["Inmovilizar sin intentar alinear el hueso", "Acomodar el hueso", "Hacerla caminar"],

     0, "Solo se limita el movimiento. No se debe alinear ni acomodar el hueso."),



    ("¿Cuál es el rango normal de temperatura de un perro o un gato?",

     ["35.0 a 36.5 °C", "37.5 a 39.5 °C", "40.0 a 41.5 °C"],

     1, "El rango normal es de 37.5 °C a 39.5 °C."),



    ("Tu gato macho intenta orinar y no puede. ¿Qué haces?",

     ["Esperar a mañana", "Darle agua con azúcar", "Ir de inmediato al veterinario"],

     2, "Puede ser una obstrucción urinaria y es una emergencia veterinaria."),



    ("Tu mascota se está ahogando con un objeto. ¿Qué haces?",

     ["Meter los dedos a ciegas", "Quitarlo solo si es visible y seguro", "Darle agua"],

     1, "No se introducen los dedos a ciegas: puedes empujar el objeto más adentro."),

]





# =====================================================================

# 2. BASE DE CONOCIMIENTO: REGLAS SI-ENTONCES

# =====================================================================

reglas = [



    # ======================== PERROS ========================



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



    {"id": "RG-05", "si": ["gato", "herido"],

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



    # ---------- Reglas nuevas solo para gatos ----------

    {"id": "RG-26", "si": ["gato", "quemadura"],

     "entonces": ["enfriar_quemadura", "ir_medico"]},



    {"id": "RG-27", "si": ["gato", "urinario", "macho", "no_puede_orinar"],

     "entonces": ["medico_inmediato"]},



    {"id": "RG-28", "si": ["gato", "urinario", "sangre_orina"],

     "entonces": ["ir_medico"]},



    {"id": "RG-29", "si": ["gato", "urinario", "puede_orinar"],

     "entonces": ["vigilar_orina"]},

]





# ---------------------------------------------------------------------

# Reglas nuevas que valen igual para perro y gato.

# regla_ambos() crea dos reglas (una RP- para perro y una RG- para gato)

# para no escribir lo mismo dos veces.

# ---------------------------------------------------------------------

def regla_ambos(numero, si, entonces):

    reglas.append({"id": "RP-" + numero, "si": ["perro"] + si, "entonces": entonces})

    reglas.append({"id": "RG-" + numero, "si": ["gato"] + si, "entonces": entonces})





# Heridas y hemorragias

regla_ambos("30", ["sangra"],

            ["presion_10_min", "no_ligadura", "evitar_contaminacion"])

regla_ambos("31", ["herida_grave"],

            ["no_sacar_objeto_clavado", "veterinario_urgente"])

regla_ambos("32", ["signos_shock"],

            ["abrigar_mascota", "veterinario_urgente"])

regla_ambos("33", ["sangrado_no_controlado"],

            ["veterinario_urgente"])



# Quemaduras

regla_ambos("34", ["quemadura_grave"],

            ["veterinario_urgente"])



# Respiración

regla_ambos("35", ["dificultad_respirar"],

            ["aire_fresco", "veterinario_urgente"])

regla_ambos("36", ["colapso_respiratorio"],

            ["ir_a_paro", "veterinario_urgente"])



# Intoxicaciones

regla_ambos("37", ["veneno_conocido"], ["llevar_etiqueta"])

regla_ambos("38", ["veneno_desconocido"], ["buscar_envases"])

regla_ambos("39", ["sintomas_graves"],

            ["pedir_ayuda", "no_provocar_vomito"])



# Golpe de calor

regla_ambos("40", ["colapso_calor"],

            ["pedir_ayuda", "no_forzar_agua"])

regla_ambos("41", ["cara_chata"], ["vigilar_cara_chata"])



# Fracturas

regla_ambos("42", ["fractura_abierta"],

            ["cubrir_herida_fractura", "veterinario_urgente"])

regla_ambos("43", ["trauma_fuerte"],

            ["mover_con_cuidado", "veterinario_urgente"])



# Picaduras

regla_ambos("44", ["hinchazon_cara"],

            ["reaccion_alergica", "veterinario_urgente"])

regla_ambos("45", ["aguijon_visible"], ["retirar_aguijon"])



# Paro

regla_ambos("46", ["sin_ayuda"], ["llamar_altavoz"])



# Químicos

regla_ambos("47", ["quimico_ojos"],

            ["enjuagar_ojos", "veterinario_urgente"])

regla_ambos("48", ["producto_conocido"], ["llevar_etiqueta"])

regla_ambos("49", ["ingirio_quimico"],

            ["no_provocar_vomito", "veterinario_urgente"])



# Electrocución

regla_ambos("50", ["corriente_activa"], ["no_tocar"])

regla_ambos("51", ["quemadura_electrica"], ["revision_quemadura_electrica"])

regla_ambos("52", ["no_respira"], ["ir_a_paro", "pedir_ayuda"])



# Cachorros

regla_ambos("53", ["frio"], ["calentar_gradual"])

regla_ambos("54", ["cachorro_grave"], ["veterinario_urgente"])





# 3. BASE DE ACCIONES 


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



    # ---------- Acciones nuevas ----------

    "no_sacar_objeto_clavado":

        "Si hay un objeto clavado, no lo retires: sujétalo con gasas o paños alrededor para que no se mueva.",



    "abrigar_mascota":

        "Mantén a la mascota abrigada, quieta y tranquila mientras la trasladas.",



    "aire_fresco":

        "Llévala a un lugar con aire fresco y mantén su vía aérea despejada.",



    "ir_a_paro":

        "Si no responde ni respira, entra a la opción Paro cardiorrespiratorio de esta aplicación y busca ayuda veterinaria de inmediato.",



    "buscar_envases":

        "Busca a su alrededor envases, plantas o restos de comida que pudo ingerir y llévalos al veterinario.",



    "no_provocar_vomito":

        "No le provoques el vómito a menos que un veterinario te lo indique.",



    "no_forzar_agua":

        "No le fuerces a beber agua si está inconsciente o convulsionando: podría ahogarse.",



    "vigilar_cara_chata":

        "En razas de cara chata la vía respiratoria puede afectarse primero: vigila su respiración y mantén la vía aérea despejada.",



    "cubrir_herida_fractura":

        "Cubre la herida con un paño limpio sin presionar el hueso expuesto.",



    "mover_con_cuidado":

        "Muévela lo menos posible y con cuidado, sosteniendo todo el cuerpo: pudo haber lesiones internas o en la columna.",



    "reaccion_alergica":

        "La hinchazón de la cara, el hocico o la garganta puede ser una reacción alérgica grave.",



    "retirar_aguijon":

        "Si ves el aguijón, retíralo raspando con una tarjeta rígida; no lo aprietes con los dedos ni con pinzas.",



    "llamar_altavoz":

        "Si estás solo, pon el teléfono en altavoz y llama al veterinario mientras atiendes a tu mascota.",



    "enjuagar_ojos":

        "Si el producto cayó en los ojos, enjuágalos con agua limpia abundante durante varios minutos.",



    "no_tocar":

        "No toques a la mascota mientras la corriente siga activa: corta la electricidad primero.",



    "revision_quemadura_electrica":

        "Las quemaduras por electricidad pueden ser más profundas de lo que parecen: necesitan revisión veterinaria.",



    "calentar_gradual":

        "Caliéntalo poco a poco con una manta o una botella tibia envuelta en tela; nunca con calor directo.",



    "vigilar_orina":

        "Vigila si intenta orinar muchas veces, si se queja o si hay sangre en la orina. Si ocurre, acude al veterinario.",

}



# 4. PREGUNTAS DEL SISTEMA

# (para qué mascota, para qué situación, pregunta, hecho si "Sí", hecho si "No")

preguntas = [



    # ---------- Herida ----------

    ("ambos", "herido",

     "¿La mascota está agresiva?",

     "agresivo", "no_agresivo"),



    ("ambos", "herido",

     "¿La herida está sangrando?",

     "sangra", "no_sangra"),



    ("ambos", "herido",

     "¿La herida es profunda o tiene un objeto clavado?",

     "herida_grave", "herida_leve"),



    # ---------- Hemorragia ----------

    ("perro", "hemorragia",

     "¿El sangrado es abundante y no se detiene?",

     "abundante", "no_abundante"),



    ("gato", "hemorragia",

     "¿El gato se resiste a la manipulación?",

     "resiste", "no_resiste"),



    ("ambos", "hemorragia",

     "¿La mascota está muy débil, pálida o desorientada?",

     "signos_shock", "sin_signos_shock"),



    ("ambos", "hemorragia",

     "¿El sangrado se detiene al presionar la herida?",

     "sangrado_controlado", "sangrado_no_controlado"),



    # ---------- Quemadura ----------

    ("ambos", "quemadura",

     "¿La quemadura es grande, tiene ampollas o la piel se ve abierta?",

     "quemadura_grave", "quemadura_leve"),



    ("ambos", "quemadura",

     "¿Respira con dificultad (por ejemplo, por humo)?",

     "dificultad_respirar", "respira_bien"),



    # ---------- Asfixia ----------

    ("ambos", "asfixia",

     "¿El objeto es visible y se puede retirar de forma segura?",

     "objeto_seguro", "no_objeto_seguro"),



    ("ambos", "asfixia",

     "¿El objeto se puede extraer sin empujarlo hacia adentro?",

     "extraible", "no_extraible"),



    ("ambos", "asfixia",

     "¿Está inconsciente o tiene la lengua o las encías azules?",

     "colapso_respiratorio", "sin_colapso_respiratorio"),



    # ---------- Intoxicación ----------

    ("ambos", "intoxicacion",

     "¿Sabes qué sustancia ingirió?",

     "veneno_conocido", "veneno_desconocido"),



    ("ambos", "intoxicacion",

     "¿Está inconsciente, convulsiona o vomita sin parar?",

     "sintomas_graves", "sin_sintomas_graves"),



    ("gato", "intoxicacion",

     "¿La intoxicación pudo ser causada por una planta?",

     "planta", "no_planta"),



    # ---------- Golpe de calor ----------

    ("ambos", "calor",

     "¿Está inconsciente o tiene convulsiones?",

     "colapso_calor", "consciente_calor"),



    ("ambos", "calor",

     "¿Respira con mucha dificultad?",

     "dificultad_respirar", "respira_bien"),



    ("ambos", "calor",

     "¿Es de una raza de cara chata (como bulldog, pug o persa)?",

     "cara_chata", "no_cara_chata"),



    # ---------- Fractura ----------

    ("ambos", "fractura",

     "¿Hay sangrado?",

     "sangra", "no_sangra"),



    ("ambos", "fractura",

     "¿Se ve el hueso o hay una herida abierta?",

     "fractura_abierta", "fractura_cerrada"),



    ("ambos", "fractura",

     "¿Fue por un golpe fuerte, atropello o caída de altura?",

     "trauma_fuerte", "trauma_leve"),



    # ---------- Picadura ----------

    ("ambos", "picadura",

     "¿Se le hinchó la cara, el hocico o la garganta?",

     "hinchazon_cara", "sin_hinchazon_cara"),



    ("ambos", "picadura",

     "¿Se ve el aguijón clavado?",

     "aguijon_visible", "sin_aguijon"),



    ("ambos", "picadura",

     "¿Respira con dificultad?",

     "dificultad_respirar", "respira_bien"),



    # ---------- Paro ----------

    ("ambos", "paro",

     "¿Hay algo obstruyendo la vía aérea?",

     "obstruccion", "no_obstruccion"),



    ("ambos", "paro",

     "¿Se sospecha de intoxicación?",

     "intoxicacion", "no_intoxicacion"),



    ("perro", "paro",

     "¿El perro es grande?",

     "grande", "pequeno"),



    ("ambos", "paro",

     "¿Hay alguien más que pueda ayudarte?",

     "hay_ayuda", "sin_ayuda"),



    # ---------- Químicos ----------

    ("ambos", "quimico",

     "¿El producto cayó en los ojos?",

     "quimico_ojos", "quimico_no_ojos"),



    ("ambos", "quimico",

     "¿Tienes el envase o sabes qué producto es?",

     "producto_conocido", "producto_desconocido"),



    ("ambos", "quimico",

     "¿La mascota lamió o se tragó el producto?",

     "ingirio_quimico", "no_ingirio_quimico"),



    # ---------- Electrocución ----------

    ("ambos", "electrocucion",

     "¿La corriente sigue conectada?",

     "corriente_activa", "corriente_cortada"),



    ("ambos", "electrocucion",

     "¿Respira y está consciente?",

     "respira", "no_respira"),



    ("ambos", "electrocucion",

     "¿Tiene quemaduras en la boca o en la piel?",

     "quemadura_electrica", "sin_quemadura_electrica"),



    # ---------- Cachorro ----------

    ("ambos", "cachorro",

     "¿Está frío al tacto?",

     "frio", "no_frio"),



    ("ambos", "cachorro",

     "¿Está muy débil, no responde o tiene las encías pálidas?",

     "cachorro_grave", "cachorro_estable"),



    ("ambos", "cachorro",

     "¿Se sospecha de hipoglucemia?",

     "hipoglucemia", "no_hipoglucemia"),



    # ---------- Problema urinario ----------

    ("gato", "urinario",

     "¿El gato intenta orinar pero no puede?",

     "no_puede_orinar", "puede_orinar"),



    ("gato", "urinario",

     "¿Es macho?",

     "macho", "hembra"),



    ("gato", "urinario",

     "¿Hay sangre en la orina?",

     "sangre_orina", "sin_sangre_orina"),

]



# 5. MOTOR DE INFERENCIA - ENCADENAMIENTO HACIA ADELANTE


def motor_inferencia(hechos_iniciales):

    """Recibe los hechos (mascota, situación y respuestas del usuario)*

*&#xA0;   y devuelve tres cosas:*

*&#xA0;     1) la lista de textos de las acciones que se deben mostrar*

*&#xA0;     2) todos los hechos finales (por si hace falta saber si es urgente)*

*&#xA0;     3) la lista de ids de las reglas que se activaron*



*&#xA0;   Se revisan todas las reglas: si todos los hechos del SI existen,*

*&#xA0;   la regla se activa y sus conclusiones (ENTONCES) se agregan a los hechos.*

*&#xA0;   Se repite hasta que ya no haya conclusiones nuevas.*

*&#xA0;   """

    hechos = set(hechos_iniciales)

    reglas_activadas = []

    acciones_mostradas = []      # aquí guardamos los textos, en orden



    cambio = True



    while cambio:

        cambio = False



        for regla in reglas:

            identificador = regla["id"]



            # Evitar ejecutar una regla dos veces

            if identificador in reglas_activadas:

                continue



            # Comprobar si todos los hechos del SI existen

            if all(hecho in hechos for hecho in regla["si"]):

                reglas_activadas.append(identificador)



                # Agregar las conclusiones nuevas

                for nuevo_hecho in regla["entonces"]:

                    if nuevo_hecho not in hechos:

                        hechos.add(nuevo_hecho)

                        cambio = True



                    # Guardar cada acción una sola vez

                    if nuevo_hecho in acciones:

                        texto = acciones[nuevo_hecho]

                        if texto not in acciones_mostradas:

                            acciones_mostradas.append(texto)



    return acciones_mostradas, hechos, reglas_activadas





def preguntas_para(mascota, situacion):

    """Devuelve las preguntas que corresponden a esta mascota y situación."""

    lista = []

    for pregunta in preguntas:

        tipo_mascota, tipo_situacion = pregunta[0], pregunta[1]

        if tipo_mascota in [mascota, "ambos"] and tipo_situacion == situacion:

            lista.append(pregunta)

    return lista





def validar_base_conocimiento():

    """Comprueba que las reglas tengan ids únicos y que cada acción tenga texto."""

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






# 6. FUNCIONES PARA GUARDAR EL VETERINARIO

def leer_veterinario():

    """Lee el nombre y teléfono guardados. Si no hay archivo, devuelve vacío."""

    try:

        lineas = ARCHIVO_VET.read_text(encoding="utf-8").splitlines()

        return lineas[0], lineas[1]

    except (OSError, IndexError):

        return "", ""





def guardar_veterinario(nombre, telefono):

    ARCHIVO_VET.write_text(nombre + "\n" + telefono, encoding="utf-8")





# 7. INTERFAZ GRÁFICA


class AplicacionMascotas:

    def __init__(self, root):

        self.root = root

        root.title("Primeros auxilios para mascotas")

        root.geometry("950x720")

        root.configure(bg=COLOR_FONDO)



        # Frame principal: aquí se dibuja cada pantalla

        self.contenedor = tk.Frame(root, bg=COLOR_FONDO)

        self.contenedor.pack(fill="both", expand=True, padx=22, pady=22)

        # Guardamos las imágenes para que Tkinter no las borre de memoria

        self.imagenes = {}



        # Lista con las consultas que se hacen mientras el programa está abierto

        self.historial = []



        # Atajo: la tecla Escape regresa al inicio

        root.bind("<Escape>", lambda evento: self.mostrar_inicio())



        self.mostrar_inicio()




    # Funciones de ayuda

    def nueva_pantalla(self, titulo):

        """Borra la pantalla anterior y crea un marco nuevo con título."""

        for widget in self.contenedor.winfo_children():

            widget.destroy()



        marco = tk.Frame(self.contenedor, bg=COLOR_FONDO,

                         highlightbackground=COLOR_MARCO, highlightthickness=8)

        marco.pack(fill="both", expand=True)



        # Imagen de fondo que ocupa toda la pantalla.

        try:

            imagen_original = Image.open(CARPETA / ARCHIVO_FONDO).convert("RGB")

            fondo_label = tk.Label(marco, bd=0)

            fondo_label.place(x=0, y=0, relwidth=1, relheight=1)

            def ajustar_fondo(evento):

                if evento.width > 1 and evento.height > 1:

                    imagen = imagen_original.resize(

                        (evento.width, evento.height),

                        Image.Resampling.LANCZOS

                    )

                    self.fondo_img = ImageTk.PhotoImage(imagen)

                    fondo_label.config(image=self.fondo_img)

            marco.bind("<Configure>", ajustar_fondo)

        except Exception as error:

            print("No se pudo cargar la imagen de fondo:", error)



        tk.Label(marco, text=titulo, bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 22, "bold")).pack(pady=(12, 12))

        return marco



    def cargar_imagen(self, nombre, tamano=TAMANO_IMAGEN):

        
        return self.cargar_png(MASCOTAS[nombre]["imagen"], tamano)



    def cargar_png(self, archivo, tamano):

       

        clave = (archivo, tamano)

        if clave in self.imagenes:

            return self.imagenes[clave]

        try:

            imagen = tk.PhotoImage(file=str(CARPETA / archivo))


            lado_grande = max(imagen.width(), imagen.height())

            escala = Fraction(tamano, lado_grande).limit_denominator(50)

            if escala.numerator < 1:

                escala = Fraction(1, 50)



            imagen = imagen.zoom(escala.numerator).subsample(escala.denominator)



            self.imagenes[clave] = imagen

            return imagen

        except tk.TclError:

            print("No se pudo cargar la imagen:", archivo)

            return None



    def boton(self, padre, texto, comando, ancho=None, letra=12, pady=8, hover=True):


        b = tk.Button(padre, text=texto, command=comando,

                      font=("Arial", letra, "bold"), bg=COLOR_BOTON,

                      fg=COLOR_TEXTO, activebackground=COLOR_BOTON_ACTIVO,

                      relief="flat", cursor="hand2", padx=14, pady=pady)

        if ancho:

            b.config(width=ancho)

        if hover:

            b.bind("<Enter>", lambda e: b.config(bg=COLOR_BOTON_ACTIVO))

            b.bind("<Leave>", lambda e: b.config(bg=COLOR_BOTON))

        return b



    def crear_caja_texto(self, marco, alto=12):


        zona = tk.Frame(marco, bg=COLOR_FONDO)

        zona.pack(fill="both", expand=True, padx=35, pady=10)



        barra = tk.Scrollbar(zona)

        barra.pack(side="right", fill="y")



        texto = tk.Text(zona, wrap="word", font=("Arial", 13), bg="white",

                        fg=COLOR_TEXTO, relief="flat", padx=22, pady=20,

                        height=alto, yscrollcommand=barra.set)

        texto.pack(side="left", fill="both", expand=True)

        barra.config(command=texto.yview)



        texto.tag_configure("titulo", font=("Arial", 13, "bold"))

        return texto



    def boton_inicio(self, marco):

        

        self.boton(marco, "Regresar al inicio", self.mostrar_inicio).pack(pady=12)



   

    # Pantalla 1: inicio (elegir mascota + funciones extra)
    def mostrar_inicio(self):

        marco = self.nueva_pantalla("PRIMEROS AUXILIOS PARA MASCOTAS")



        tk.Label(marco, text="Selecciona tu mascota",

                 bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 16)).pack(pady=(0, 6))



        fila = tk.Frame(marco, bg=COLOR_FONDO)

        fila.pack()



        for nombre in MASCOTAS:

            imagen = self.cargar_imagen(nombre)

            comando = lambda n=nombre: self.mostrar_mascota(n)



            if imagen:

                b = tk.Button(fila, image=imagen, text=nombre, compound="top",

                              command=comando, font=("Arial", 20, "bold"),

                              bg=COLOR_BOTON, fg=COLOR_TEXTO,

                              activebackground=COLOR_BOTON_ACTIVO,

                              relief="flat", cursor="hand2",

                              width=TAMANO_IMAGEN + 40,

                              height=TAMANO_IMAGEN + 70)

            else:

                b = tk.Button(fila, text=nombre,

                              command=comando, font=("Arial", 40, "bold"),

                              bg=COLOR_BOTON, fg=COLOR_TEXTO,

                              activebackground=COLOR_BOTON_ACTIVO,

                              relief="flat", cursor="hand2",

                              width=7, height=3)



            # Efecto al pasar el mouse

            b.bind("<Enter>", lambda e, boton=b: boton.config(bg=COLOR_BOTON_ACTIVO))

            b.bind("<Leave>", lambda e, boton=b: boton.config(bg=COLOR_BOTON))

            b.pack(side="left", padx=40)



        # Botones de las funciones extra (3 columnas)

        extras = [

            ("🎓 Quiz", self.iniciar_quiz),

            ("🕘 Historial", self.mostrar_historial),

            ("ℹ Cómo funciona", self.mostrar_acerca),

        ]



        cuadricula = tk.Frame(marco, bg=COLOR_FONDO)

        cuadricula.pack(pady=(16, 8))



        for i, (texto, comando) in enumerate(extras):

            self.boton(cuadricula, texto, comando, ancho=18, letra=11).grid(

                row=i // 3, column=i % 3, padx=6, pady=4)



  

    # Pantalla 2: elegir situación

    def mostrar_mascota(self, nombre):

        marco = self.nueva_pantalla("Primeros auxilios: " + nombre)



        imagen = self.cargar_imagen(nombre, TAMANO_IMAGEN_CHICA)

        if imagen:

            tk.Label(marco, image=imagen, bg=COLOR_FONDO).pack(pady=2)



        tk.Label(marco, text="¿Qué situación presenta tu mascota?",

                 bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 12)).pack(pady=(2, 8))



        cuadricula = tk.Frame(marco, bg=COLOR_FONDO)

        cuadricula.pack()



        for i, (etiqueta, clave) in enumerate(SITUACIONES[nombre]):

            comando = lambda e=etiqueta, c=clave: self.iniciar_consulta(nombre, e, c)

            self.boton(cuadricula, etiqueta, comando, ancho=ANCHO_BOTON_PROBLEMA,

                       letra=LETRA_BOTON_PROBLEMA, pady=ALTO_BOTON_PROBLEMA

                       ).grid(row=i // 2, column=i % 2, padx=6, pady=3)



        self.boton(marco, "Regresar al inicio", self.mostrar_inicio).pack(pady=12)



   

    # Pantalla 3: preguntas del sistema (una por una)


    def iniciar_consulta(self, nombre, etiqueta, situacion):

    

        hechos = [nombre.lower(), situacion]

        lista = preguntas_para(nombre.lower(), situacion)

        self.mostrar_pregunta(nombre, etiqueta, hechos, lista, 0)



    def mostrar_pregunta(self, nombre, etiqueta, hechos, lista, indice):

        # Si ya no hay más preguntas, ejecutamos el motor

        if indice >= len(lista):

            self.mostrar_resultado(nombre, etiqueta, hechos)

            return



        marco = self.nueva_pantalla(etiqueta)



        tk.Label(marco, text="Pregunta " + str(indice + 1) + " de " + str(len(lista)),

                 bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 11)).pack()



        # Barra de progreso

        ttk.Progressbar(marco, length=400, maximum=len(lista),

                        value=indice).pack(pady=8)



        tk.Label(marco, text=lista[indice][2], bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 18, "bold"), wraplength=700,

                 justify="center").pack(pady=40)



        # Cada respuesta agrega su hecho (hecho_si o hecho_no) y pasa a la siguiente

        def responder(hecho):

            self.mostrar_pregunta(nombre, etiqueta, hechos + [hecho], lista, indice + 1)



        botones = tk.Frame(marco, bg=COLOR_FONDO)

        botones.pack()

        self.boton(botones, "Sí", lambda: responder(lista[indice][3]),

                   ancho=8, letra=14).pack(side="left", padx=20)

        self.boton(botones, "No", lambda: responder(lista[indice][4]),

                   ancho=8, letra=14).pack(side="left", padx=20)



        self.boton(marco, "Cancelar", lambda: self.mostrar_mascota(nombre)).pack(pady=30)



  

    # Pantalla 4: resultado del motor de inferencia

    def mostrar_resultado(self, nombre, etiqueta, hechos):

        situacion = hechos[1]



        # El motor devuelve las acciones, los hechos finales y las reglas activadas

        lista_acciones, hechos_finales, reglas_activadas = motor_inferencia(hechos)



        # ¿Es una urgencia?

        urgente = ("veterinario_urgente" in hechos_finales

                   or "medico_inmediato" in hechos_finales)



        # Guardamos la consulta en el historial

        self.historial.append((datetime.now().strftime("%H:%M"), nombre, etiqueta, urgente))



        self.dibujar_resultado(nombre, etiqueta, situacion, lista_acciones,

                               urgente, reglas_activadas)



    def dibujar_resultado(self, nombre, etiqueta, situacion, lista_acciones,

                          urgente, reglas_activadas):

        marco = self.nueva_pantalla(etiqueta)



        # Si es urgente: aviso rojo, sonido y datos del veterinario

        if urgente:

            tk.Label(marco, text="⚠ URGENTE: lleva a tu mascota al veterinario ahora",

                     bg=COLOR_URGENTE, fg="white", font=("Arial", 14, "bold"),

                     pady=6).pack(fill="x", padx=35)

            self.root.bell()



            nombre_vet, telefono = leer_veterinario()

            if nombre_vet or telefono:

                tk.Label(marco, text="Tu veterinario: " + nombre_vet + "   Tel: " + telefono,

                         bg=COLOR_FONDO, fg=COLOR_TEXTO,

                         font=("Arial", 12, "bold")).pack(pady=(6, 0))



        texto = self.crear_caja_texto(marco, 10)

        texto.insert("end", "Qué hacer:\n", "titulo")



        if lista_acciones:

            for numero, paso in enumerate(lista_acciones, start=1):

                texto.insert("end", str(numero) + ". " + paso + "\n")

        else:

            texto.insert("end", "No se encontraron reglas aplicables.\n"

                                "Se recomienda consultar a un médico veterinario.\n")



        texto.configure(state="disabled")  # que no se pueda editar



        tk.Label(marco,

                 text="Importante: esta información es orientativa "

                      "y no sustituye al veterinario.",

                 bg=COLOR_FONDO, fg="#f2210e",

                 font=("Arial", 10, "bold")).pack(pady=4)



        fila1 = tk.Frame(marco, bg=COLOR_FONDO)

        fila1.pack(pady=(6, 0))



        # Solo en paro cardiorrespiratorio: metrónomo de RCP

        if situacion == "paro":

            self.boton(fila1, "Metrónomo de RCP",

                       lambda: self.mostrar_metronomo(nombre), letra=11).pack(side="left", padx=6)



        



        fila2 = tk.Frame(marco, bg=COLOR_FONDO)

        fila2.pack(pady=(0, 10))

        self.boton(fila2, "Regresar a " + nombre,

                   lambda: self.mostrar_mascota(nombre)).pack(side="left", padx=8)

        self.boton(fila2, "Inicio", self.mostrar_inicio).pack(side="left", padx=8)



    def mostrar_reglas(self, nombre, etiqueta, situacion, lista_acciones,

                       urgente, reglas_activadas):

       
        marco = self.nueva_pantalla("Reglas activadas")



        texto = self.crear_caja_texto(marco, 14)

        texto.insert("end", "El motor activó " + str(len(reglas_activadas))

                            + " reglas, en este orden:\n\n", "titulo")



        # Buscamos cada regla por su id para mostrar su SI y su ENTONCES

        por_id = {r["id"]: r for r in reglas}

        for identificador in reglas_activadas:

            r = por_id[identificador]

            texto.insert("end", identificador + ":  SI " + " y ".join(r["si"]) + "\n")

            texto.insert("end", "        ENTONCES " + ", ".join(r["entonces"]) + "\n\n")



        texto.configure(state="disabled")



        self.boton(marco, "Regresar al resultado",

                   lambda: self.dibujar_resultado(nombre, etiqueta, situacion,

                                                  lista_acciones, urgente,

                                                  reglas_activadas)).pack(pady=12)



    def armar_texto(self, nombre, etiqueta, lista_acciones):

     
        lineas = ["PRIMEROS AUXILIOS - " + nombre.upper() + ": " + etiqueta,

                  datetime.now().strftime("%d/%m/%Y %H:%M"),

                  "",

                  "Qué hacer:"]

        for numero, paso in enumerate(lista_acciones, start=1):

            lineas.append(str(numero) + ". " + paso)

        lineas.append("")

        lineas.append("Esta información es orientativa y no sustituye al veterinario.")

        return "\n".join(lineas)



    def copiar(self, contenido, aviso):

        self.root.clipboard_clear()

        self.root.clipboard_append(contenido)

        aviso.config(text="¡Instrucciones copiadas!")



    def guardar_txt(self, contenido, aviso):

        ruta = filedialog.asksaveasfilename(defaultextension=".txt",

                                            filetypes=[("Texto", "*.txt")],

                                            initialfile="primeros_auxilios.txt")

        if not ruta:

            return

        try:

            with open(ruta, "w", encoding="utf-8") as archivo:

                archivo.write(contenido)

            aviso.config(text="Guardado en: " + ruta)

        except OSError:

            aviso.config(text="No se pudo guardar el archivo.")



    


    # Extra 2: quiz

    def iniciar_quiz(self):

        # Elegimos 5 preguntas al azar

        lista = random.sample(PREGUNTAS_QUIZ, 5)

        self.mostrar_quiz_pregunta(lista, 0, 0)



    def mostrar_quiz_pregunta(self, lista, indice, aciertos):

        if indice >= len(lista):

            self.mostrar_quiz_final(len(lista), aciertos)

            return



        pregunta, opciones, correcta, explicacion = lista[indice]

        marco = self.nueva_pantalla("Quiz de primeros auxilios")



        tk.Label(marco, text="Pregunta " + str(indice + 1) + " de " + str(len(lista))

                             + "   |   Aciertos: " + str(aciertos),

                 bg=COLOR_FONDO, fg=COLOR_TEXTO, font=("Arial", 11)).pack()



        tk.Label(marco, text=pregunta, bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 16, "bold"), wraplength=700).pack(pady=20)



        botones = []

        lbl_explicacion = tk.Label(marco, text="", bg=COLOR_FONDO, fg=COLOR_TEXTO,

                                   font=("Arial", 12), wraplength=700)

        zona_siguiente = tk.Frame(marco, bg=COLOR_FONDO)



        def elegir(i):

            # Bloqueamos los botones y pintamos verde la correcta

            for b in botones:

                b.config(state="disabled", disabledforeground=COLOR_TEXTO)

            botones[correcta].config(bg=COLOR_BIEN)



            nuevos_aciertos = aciertos

            if i == correcta:

                nuevos_aciertos = aciertos + 1

                mensaje = "¡Correcto! "

            else:

                botones[i].config(bg=COLOR_MAL)

                mensaje = "Incorrecto. "



            lbl_explicacion.config(text=mensaje + explicacion)

            self.boton(zona_siguiente, "Siguiente",

                       lambda: self.mostrar_quiz_pregunta(lista, indice + 1, nuevos_aciertos)

                       ).pack()



        for i, opcion in enumerate(opciones):

            b = self.boton(marco, opcion, lambda i=i: elegir(i), ancho=45, hover=False)

            b.pack(pady=4)

            botones.append(b)



        lbl_explicacion.pack(pady=12)

        zona_siguiente.pack()

        self.boton(marco, "Salir del quiz", self.mostrar_inicio, letra=10, pady=4).pack(pady=12)



    def mostrar_quiz_final(self, total, aciertos):

        marco = self.nueva_pantalla("Resultado del quiz")



        tk.Label(marco, text=str(aciertos) + " de " + str(total) + " correctas",

                 bg=COLOR_FONDO, fg=COLOR_TEXTO, font=("Arial", 26, "bold")).pack(pady=30)



        if aciertos == total:

            mensaje = "¡Excelente! Estás muy bien preparado para ayudar a tu mascota."

        elif aciertos >= 3:

            mensaje = "¡Muy bien! Repasa las respuestas que fallaste."

        else:

            mensaje = "Sigue practicando: revisa las situaciones en la aplicación."



        tk.Label(marco, text=mensaje, bg=COLOR_FONDO, fg=COLOR_TEXTO,

                 font=("Arial", 14), wraplength=700).pack(pady=10)



        self.boton(marco, "Repetir quiz", self.iniciar_quiz).pack(pady=8)


    



    # Extra 5: historial de consultas

    def mostrar_historial(self):

        marco = self.nueva_pantalla("Historial de consultas")



        texto = self.crear_caja_texto(marco, 12)



        if self.historial:

            for hora, mascota, situacion, urgente in reversed(self.historial):

                linea = hora + "  -  " + mascota + ": " + situacion

                if urgente:

                    linea += "   (URGENTE)"

                texto.insert("end", linea + "\n")

        else:

            texto.insert("end", "Todavía no has hecho ninguna consulta.")



        texto.configure(state="disabled")



        def borrar():

            self.historial.clear()

            self.mostrar_historial()



        if self.historial:

            self.boton(marco, "Borrar historial", borrar, letra=11).pack(pady=4)


    # Extra 6: cómo funciona el sistema experto

    def mostrar_acerca(self):

        marco = self.nueva_pantalla("Cómo funciona")


        
        texto = self.crear_caja_texto(marco, 14)
        self.boton(marco, "Salir", self.mostrar_inicio).pack(pady=12)


        texto.insert("end", "Sistema experto con encadenamiento hacia adelante\n\n", "titulo")

        texto.insert("end", "1. Tú eliges la mascota y la situación: esos son los hechos iniciales.\n")

        texto.insert("end", "2. El sistema te hace preguntas de Sí o No; cada respuesta "

                            "agrega un hecho nuevo.\n")

        texto.insert("end", "3. El motor de inferencia revisa las reglas SI-ENTONCES. "

                            "Si todos los hechos del SI existen, la regla se activa y "

                            "sus conclusiones se agregan a los hechos.\n")

        texto.insert("end", "4. Eso se repite hasta que ya no se activa ninguna regla nueva.\n")

        texto.insert("end", "5. Las acciones obtenidas se muestran como pasos en pantalla.\n\n")



        texto.insert("end", "Tamaño de la base de conocimiento\n", "titulo")

        texto.insert("end", "Reglas: " + str(len(reglas)) + "\n")

        texto.insert("end", "Acciones: " + str(len(acciones)) + "\n")

        texto.insert("end", "Preguntas: " + str(len(preguntas)) + "\n\n")



        texto.insert("end", "Importante\n", "titulo")

        texto.insert("end", "Esta información es orientativa y no sustituye al veterinario. "

                            "Tip: la tecla Escape te regresa al inicio.")



        texto.configure(state="disabled")


# 7. INICIO DEL PROGRAMA

if __name__ == "__main__":

    validar_base_conocimiento()

    ventana = tk.Tk()

    app = AplicacionMascotas(ventana)

    ventana.mainloop()
