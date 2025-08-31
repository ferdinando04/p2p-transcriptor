# Transcripción de Audio con Whisper

Este proyecto proporciona scripts para transcribir archivos de audio a texto utilizando OpenAI Whisper. Incluye dos versiones: una completa con múltiples opciones y una simplificada para uso rápido.

## Características

- ✅ Soporte para múltiples formatos de audio (MP3, WAV, M4A, FLAC, OGG, AAC)
- ✅ Diferentes modelos de Whisper (tiny, base, small, medium, large)
- ✅ Detección automática de idioma o especificación manual
- ✅ Transcripción y traducción
- ✅ Procesamiento de archivos individuales o directorios completos
- ✅ Logging detallado y manejo de errores
- ✅ Compatibilidad con Linux, macOS y Windows

## Requisitos

- Python 3.8 o superior
- FFmpeg (debe estar en el PATH o en el directorio del proyecto)
- Las dependencias listadas en `requirements.txt`

## Instalación

1. **Clonar o descargar el proyecto**

2. **Instalar dependencias de Python:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Instalar FFmpeg:**

   **Ubuntu/Debian:**
   ```bash
   sudo apt update
   sudo apt install ffmpeg
   ```

   **macOS (con Homebrew):**
   ```bash
   brew install ffmpeg
   ```

   **Windows:**
   - Descargar desde [ffmpeg.org](https://ffmpeg.org/download.html)
   - Agregar al PATH o colocar `ffmpeg.exe` en el directorio del proyecto

## Uso

### Script Completo (`transcribir.py`)

El script principal con todas las funcionalidades:

```bash
# Uso básico
python transcribir.py audio.mp3

# Especificar archivo de salida
python transcribir.py audio.mp3 -o transcripcion.txt

# Usar modelo más preciso
python transcribir.py audio.mp3 -m medium

# Especificar idioma
python transcribir.py audio.mp3 -l es

# Traducir a inglés
python transcribir.py audio.mp3 --task translate

# Procesar directorio completo
python transcribir.py /ruta/audio/ -d

# Procesar directorio con directorio de salida
python transcribir.py /ruta/audio/ -d --output-dir /ruta/salida/

# Modo verbose para más información
python transcribir.py audio.mp3 -v
```

**Opciones disponibles:**
- `-o, --output`: Archivo de salida
- `-m, --model`: Modelo Whisper (tiny, base, small, medium, large)
- `-l, --language`: Idioma del audio (es, en, fr, etc.)
- `--task`: Tarea (transcribe o translate)
- `-d, --directory`: Procesar directorio completo
- `--output-dir`: Directorio de salida para transcripciones
- `--extensions`: Extensiones de archivo a procesar
- `-v, --verbose`: Modo verbose

### Script Simple (`transcribir_simple.py`)

Versión simplificada para uso rápido:

```bash
# Uso básico
python transcribir_simple.py audio.mp3

# Especificar modelo
python transcribir_simple.py audio.mp3 medium

# Especificar modelo e idioma
python transcribir_simple.py audio.mp3 base es
```

## Modelos de Whisper

| Modelo | Tamaño | Memoria | Velocidad | Precisión |
|--------|--------|---------|-----------|-----------|
| tiny   | 39 MB  | ~1 GB   | Muy rápida| Baja      |
| base   | 74 MB  | ~1 GB   | Rápida    | Media     |
| small  | 244 MB | ~2 GB   | Media     | Buena     |
| medium | 769 MB | ~5 GB   | Lenta     | Muy buena |
| large  | 1550 MB| ~10 GB  | Muy lenta | Excelente |

**Recomendación:** Usa `base` para la mayoría de casos, `medium` para mejor precisión, y `tiny` para procesamiento rápido.

## Formatos de Audio Soportados

- MP3
- WAV
- M4A
- FLAC
- OGG
- AAC

## Idiomas Soportados

Whisper soporta más de 100 idiomas. Algunos códigos comunes:
- `es`: Español
- `en`: Inglés
- `fr`: Francés
- `de`: Alemán
- `it`: Italiano
- `pt`: Portugués
- `ja`: Japonés
- `ko`: Coreano
- `zh`: Chino

## Ejemplos de Uso

### Transcripción básica
```bash
python transcribir.py entrevista.mp3
```

### Transcripción en español con modelo preciso
```bash
python transcribir.py podcast.mp3 -m medium -l es
```

### Traducir audio español a inglés
```bash
python transcribir.py audio_espanol.mp3 --task translate
```

### Procesar carpeta completa de audios
```bash
python transcribir.py /carpeta/audios/ -d --output-dir /carpeta/transcripciones/
```

### Transcripción rápida con script simple
```bash
python transcribir_simple.py audio.mp3 base es
```

## Solución de Problemas

### Error: "FFmpeg no encontrado"
- Instala FFmpeg siguiendo las instrucciones de instalación
- Asegúrate de que esté en el PATH del sistema
- En Windows, coloca `ffmpeg.exe` en el directorio del proyecto

### Error: "CUDA out of memory"
- Usa un modelo más pequeño (tiny o base)
- Cierra otras aplicaciones que usen GPU
- Reduce el tamaño del archivo de audio

### Transcripción lenta
- Usa el modelo `tiny` para mayor velocidad
- Considera dividir archivos largos en segmentos más pequeños

### Baja precisión
- Usa un modelo más grande (medium o large)
- Asegúrate de que el audio tenga buena calidad
- Especifica el idioma correcto con `-l`

## Estructura del Proyecto

```
.
├── transcribir.py          # Script completo con todas las opciones
├── transcribir_simple.py   # Script simplificado para uso rápido
├── requirements.txt        # Dependencias de Python
├── README.md              # Este archivo
└── audio.mp3              # Archivo de ejemplo (agregar tu propio audio)
```

## Créditos

- [OpenAI Whisper](https://github.com/openai/whisper) - Modelo de transcripción
- [FFmpeg](https://ffmpeg.org/) - Procesamiento de audio

## Licencia

Este proyecto está bajo la licencia MIT. Puedes usarlo libremente para proyectos personales y comerciales.

