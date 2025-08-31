#!/usr/bin/env python3
"""
Archivo de configuración para los scripts de transcripción
Modifica estos valores según tus preferencias
"""

# Configuración del modelo Whisper
DEFAULT_MODEL = "base"  # Opciones: tiny, base, small, medium, large
DEFAULT_LANGUAGE = None  # None para detección automática, o 'es', 'en', 'fr', etc.

# Configuración de transcripción
DEFAULT_TASK = "transcribe"  # 'transcribe' o 'translate'
VERBOSE_MODE = True  # Mostrar información detallada durante la transcripción

# Configuración de archivos
DEFAULT_OUTPUT_DIR = "transcripciones"  # Directorio por defecto para transcripciones
SUPPORTED_EXTENSIONS = [
    ".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac",
    ".MP3", ".WAV", ".M4A", ".FLAC", ".OGG", ".AAC"
]

# Configuración de logging
LOG_LEVEL = "INFO"  # DEBUG, INFO, WARNING, ERROR
LOG_FORMAT = "%(asctime)s - %(levelname)s - %(message)s"

# Configuración de procesamiento
BATCH_SIZE = 1  # Número de archivos a procesar simultáneamente
MAX_FILE_SIZE_MB = 1000  # Tamaño máximo de archivo en MB

# Configuración de idiomas comunes
LANGUAGES = {
    "español": "es",
    "english": "en",
    "français": "fr",
    "deutsch": "de",
    "italiano": "it",
    "português": "pt",
    "日本語": "ja",
    "한국어": "ko",
    "中文": "zh",
    "русский": "ru",
    "العربية": "ar",
    "हिन्दी": "hi"
}

# Configuración de modelos con información detallada
MODELS_INFO = {
    "tiny": {
        "size_mb": 39,
        "memory_gb": 1,
        "speed": "Muy rápida",
        "accuracy": "Baja",
        "description": "Ideal para procesamiento rápido y pruebas"
    },
    "base": {
        "size_mb": 74,
        "memory_gb": 1,
        "speed": "Rápida",
        "accuracy": "Media",
        "description": "Balance entre velocidad y precisión"
    },
    "small": {
        "size_mb": 244,
        "memory_gb": 2,
        "speed": "Media",
        "accuracy": "Buena",
        "description": "Mejor precisión que base"
    },
    "medium": {
        "size_mb": 769,
        "memory_gb": 5,
        "speed": "Lenta",
        "accuracy": "Muy buena",
        "description": "Alta precisión para uso profesional"
    },
    "large": {
        "size_mb": 1550,
        "memory_gb": 10,
        "speed": "Muy lenta",
        "accuracy": "Excelente",
        "description": "Máxima precisión disponible"
    }
}

# Configuración de mensajes personalizados
MESSAGES = {
    "welcome": "🎵 Transcripción de Audio con Whisper",
    "processing": "Procesando archivo...",
    "success": "✅ Transcripción completada",
    "error": "❌ Error durante la transcripción",
    "no_files": "No se encontraron archivos de audio",
    "ffmpeg_missing": "FFmpeg no encontrado. Por favor instálalo primero."
}

# Configuración de rutas
PATHS = {
    "models_cache": "~/.cache/whisper",  # Directorio de caché de modelos
    "temp_dir": "/tmp/whisper_temp",     # Directorio temporal
    "logs_dir": "logs"                   # Directorio de logs
}

# Configuración de rendimiento
PERFORMANCE = {
    "use_gpu": True,           # Usar GPU si está disponible
    "cpu_threads": 4,          # Número de hilos CPU a usar
    "chunk_length": 30,        # Longitud de chunk en segundos
    "max_initial_timestamp": 1.0  # Timestamp inicial máximo
}

# Configuración de salida
OUTPUT_FORMATS = {
    "txt": {
        "extension": ".txt",
        "description": "Archivo de texto plano"
    },
    "srt": {
        "extension": ".srt",
        "description": "Subtítulos con timestamps"
    },
    "json": {
        "extension": ".json",
        "description": "Datos completos en formato JSON"
    }
}

# Función para obtener configuración
def get_config():
    """Retorna la configuración actual"""
    return {
        "default_model": DEFAULT_MODEL,
        "default_language": DEFAULT_LANGUAGE,
        "default_task": DEFAULT_TASK,
        "verbose_mode": VERBOSE_MODE,
        "supported_extensions": SUPPORTED_EXTENSIONS,
        "models_info": MODELS_INFO,
        "languages": LANGUAGES,
        "messages": MESSAGES,
        "paths": PATHS,
        "performance": PERFORMANCE,
        "output_formats": OUTPUT_FORMATS
    }

# Función para mostrar información de modelos
def show_models_info():
    """Muestra información detallada de los modelos disponibles"""
    print("📊 Información de Modelos Whisper")
    print("=" * 60)
    
    for model_name, info in MODELS_INFO.items():
        print(f"\n🔹 Modelo: {model_name.upper()}")
        print(f"   Tamaño: {info['size_mb']} MB")
        print(f"   Memoria: ~{info['memory_gb']} GB")
        print(f"   Velocidad: {info['speed']}")
        print(f"   Precisión: {info['accuracy']}")
        print(f"   Descripción: {info['description']}")

# Función para mostrar idiomas disponibles
def show_languages():
    """Muestra los idiomas disponibles"""
    print("🌍 Idiomas Soportados")
    print("=" * 30)
    
    for language, code in LANGUAGES.items():
        print(f"   {language}: {code}")

if __name__ == "__main__":
    # Mostrar información de configuración
    print("⚙️ Configuración Actual")
    print("=" * 30)
    print(f"Modelo por defecto: {DEFAULT_MODEL}")
    print(f"Idioma por defecto: {DEFAULT_LANGUAGE or 'Detección automática'}")
    print(f"Tarea por defecto: {DEFAULT_TASK}")
    print(f"Modo verbose: {VERBOSE_MODE}")
    
    print("\n" + "=" * 50)
    show_models_info()
    
    print("\n" + "=" * 50)
    show_languages()