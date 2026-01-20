import os
import shutil
import datetime

# --- CONFIGURACIÓN ---
EXT_RAW = {'.ARW', '.CR2', '.CR3', '.NEF', '.DNG', '.ORF', '.RAF', '.SR2'}
EXT_JPG = {'.JPG', '.JPEG', '.PNG', '.HEIC'}
EXT_VIDEO = {'.MP4', '.MOV', '.AVI', '.MKV', '.M4V', '.MPG'}

def crear_guia_nomenclatura(ruta_base):
    """Crea un archivo de texto con las reglas de nombrado en la carpeta del proyecto."""
    contenido = """
================================================================
GUÍA DE NOMENCLATURA Y ORGANIZACIÓN
================================================================

REGLA DE ORO:
Nombre del archivo = FECHA_NOMBREPROYECTO_VERSIÓN_DETALLE

1. FECHA (AAMMDD): Para orden cronológico (Ej: 260115 para 15 Ene 2026).
2. NOMBRE: Corto, sin espacios (Usa_Guiones_Bajos).
3. VERSIÓN: Siempre 'V' + dos dígitos (V01, V02...).

----------------------------------------------------------------
EJEMPLOS DE FLUJO DE TRABAJO
----------------------------------------------------------------

[CARPETA: 06_EXPORTS / 00_DRAFTS] (Borradores y revisiones)
- V01: Primera versión enviada.
- V02: Segunda versión con correcciones.
-> Archivo: 260115_PromoZapatos_V01.mp4
-> Archivo: 260115_PromoZapatos_V02.mp4

[CARPETA: 06_EXPORTS / 01_FINAL] (Solo aprobados y terminados)
- MASTER: Archivo en máxima calidad para archivo.
- INSTAGRAM/YOUTUBE: Archivos comprimidos para subir.
-> Archivo: 260115_PromoZapatos_MASTER.mov
-> Archivo: 260115_PromoZapatos_INSTAGRAM.mp4

================================================================
¡NO USAR "FINAL_FINAL_V2"! :)
================================================================
    """
    ruta_txt = os.path.join(ruta_base, "!!!_LEEME_NOMENCLATURA.txt")
    try:
        with open(ruta_txt, "w", encoding="utf-8") as f:
            f.write(contenido.strip())
        print(f"📝 Guía de nomenclatura creada en: {ruta_txt}")
    except Exception as e:
        print(f"⚠️ No se pudo crear la guía de texto: {e}")

def organizar_archivos():
    directorio_origen = os.getcwd()
    contador_movidos = 0
    
    # 1. OBTENER FECHA ACTUAL (HOY)
    ahora = datetime.datetime.now()
    año_actual = ahora.strftime('%Y')
    fecha_hoy = ahora.strftime('%Y-%m-%d') 

    print(f"📂 Organizando archivos sueltos para fecha: {fecha_hoy} ...")

    # Definimos rutas BASE
    ruta_base_fotos = os.path.join(directorio_origen, "FOTOGRAFIA", año_actual, fecha_hoy)
    nombre_proyecto_video = f"{fecha_hoy}_Proyecto_Video"
    ruta_base_video = os.path.join(directorio_origen, "VIDEO_PROYECTOS", nombre_proyecto_video)

    # Banderas
    estructura_fotos_creada = False
    estructura_video_creada = False

    archivos_sueltos = [f for f in os.listdir(directorio_origen) if os.path.isfile(os.path.join(directorio_origen, f))]

    for archivo in archivos_sueltos:
        if archivo == os.path.basename(__file__):
            continue

        ruta_archivo = os.path.join(directorio_origen, archivo)
        _, extension = os.path.splitext(archivo)
        extension = extension.upper()
        
        ruta_destino_final = None

        # --- LOGICA DE FOTOS ---
        if extension in EXT_RAW or extension in EXT_JPG:
            if not estructura_fotos_creada:
                carpetas_foto = [
                    "00_JPG_REF", "01_RAW", "02_SELECCION", 
                    "03_REVELACION", "04_FINAL/Web_RRSS", "04_FINAL/Alta_Resolucion"
                ]
                for c in carpetas_foto:
                    os.makedirs(os.path.join(ruta_base_fotos, c), exist_ok=True)
                estructura_fotos_creada = True
            
            if extension in EXT_RAW:
                ruta_destino_final = os.path.join(ruta_base_fotos, "01_RAW")
            else:
                ruta_destino_final = os.path.join(ruta_base_fotos, "00_JPG_REF")

        # --- LOGICA DE VIDEO ---
        elif extension in EXT_VIDEO:
            if not estructura_video_creada:
                carpetas_video = [
                    "01_FOOTAGE",
                    "02_AUDIO/Music", "02_AUDIO/VoiceOver", "02_AUDIO/SFX",
                    "03_ASSETS", "04_PROJECT_FILES", "05_PROXIES",
                    "06_EXPORTS/00_DRAFTS", "06_EXPORTS/01_FINAL"
                ]
                for c in carpetas_video:
                    os.makedirs(os.path.join(ruta_base_video, c), exist_ok=True)
                
                # AQUI CREAMOS EL ARCHIVO DE TEXTO CON LAS INSTRUCCIONES
                crear_guia_nomenclatura(ruta_base_video)
                
                estructura_video_creada = True

            ruta_destino_final = os.path.join(ruta_base_video, "01_FOOTAGE")

        # --- MOVER ARCHIVO ---
        if ruta_destino_final:
            try:
                shutil.move(ruta_archivo, os.path.join(ruta_destino_final, archivo))
                print(f"✅ Movido: {archivo}")
                contador_movidos += 1
            except Exception as e:
                print(f"❌ Error moviendo {archivo}: {e}")

    print("---")
    print(f"🎉 Proceso terminado. {contador_movidos} archivos organizados.")

if __name__ == "__main__":
    organizar_archivos()