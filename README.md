# Media Organizer Python 📂

Este script de Python automatiza la organización de archivos multimedia (fotos y videos) en una estructura de carpetas profesional y estandarizada. Es ideal para fotógrafos y editores de video que necesitan mantener sus proyectos ordenados desde el inicio.

## ✨ Características

- **Clasificación Automática:** Separa archivos RAW, imágenes (JPG/PNG/HEIC) y videos en carpetas específicas.
- **Estructura Profesional:** Crea una jerarquía de carpetas optimizada para flujos de trabajo de post-producción.
- **Guía de Nomenclatura:** Genera automáticamente un archivo `!!!_LEEME_NOMENCLATURA.txt` con consejos para nombrar tus archivos.
- **Organización Cronológica:** Organiza las fotos por año y fecha actual.

## 🛠️ Estructura de Carpetas Generada

### Fotografía
`FOTOGRAFIA / {AÑO} / {AAAA-MM-DD} /`
- `00_JPG_REF`: Referencias rápidas.
- `01_RAW`: Archivos originales de cámara.
- `02_SELECCION`: Fotos elegidas para editar.
- `03_REVELACION`: Archivos de trabajo (Lightroom, Capture One).
- `04_FINAL`: Exportaciones terminadas (Web y Alta Res).

### Video
`VIDEO_PROYECTOS / {AAAA-MM-DD}_Proyecto_Video /`
- `01_FOOTAGE`: Clips originales.
- `02_AUDIO`: Música, SFX y locuciones.
- `03_ASSETS`: Gráficos, overlays, etc.
- `04_PROJECT_FILES`: Archivos de proyecto (PrPro, DaVinci, AE).
- `05_PROXIES`: Archivos de baja resolución para edición.
- `06_EXPORTS`: Borradores y versiones finales.

## 🚀 Cómo usarlo

### Prerrequisitos
- Tener instalado [Python 3.x](https://www.python.org/).

### Instrucciones
1. Coloca el archivo `organizar.py` en la carpeta donde tengas tus archivos sueltos (o donde quieras iniciar tu proyecto).
2. Abre una terminal o consola en esa ubicación.
3. Ejecuta el script:
   ```bash
   python organizar.py
   ```
4. ¡Listo! El script moverá los archivos a sus carpetas correspondientes según su extensión.

## ⚙️ Extensiones Soportadas

- **RAW:** .ARW, .CR2, .CR3, .NEF, .DNG, .ORF, .RAF, .SR2
- **Imágenes:** .JPG, .JPEG, .PNG, .HEIC
- **Video:** .MP4, .MOV, .AVI, .MKV, .M4V, .MPG

## 📝 Notas de Nomenclatura
El script fomenta el uso de:
`FECHA_NOMBREPROYECTO_VERSIÓN_DETALLE`
Ejemplo: `260115_PromoZapatos_V01.mp4`

---
*Desarrollado para agilizar el caos creativo.* 🚀
