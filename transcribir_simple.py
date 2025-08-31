#!/usr/bin/env python3
"""
Script Simple de Transcripción de Audio
Versión simplificada para transcripción rápida de archivos de audio
"""

import os
import sys
import whisper
import shutil
from pathlib import Path

def check_ffmpeg():
    """Verificar que FFmpeg esté disponible"""
    if not shutil.which("ffmpeg"):
        print("Error: FFmpeg no encontrado en el PATH")
        print("Por favor instala FFmpeg y asegúrate de que esté disponible")
        sys.exit(1)

def transcribe_audio(audio_file, model_name="base", language=None):
    """
    Transcribir un archivo de audio
    
    Args:
        audio_file: Ruta al archivo de audio
        model_name: Modelo Whisper a usar
        language: Idioma del audio (opcional)
    """
    try:
        # Verificar que el archivo existe
        if not os.path.exists(audio_file):
            print(f"Error: El archivo {audio_file} no existe")
            return None
        
        print(f"Transcribiendo: {audio_file}")
        print(f"Modelo: {model_name}")
        
        # Cargar modelo
        print("Cargando modelo Whisper...")
        model = whisper.load_model(model_name)
        
        # Opciones de transcripción
        options = {"verbose": True}
        if language:
            options["language"] = language
            print(f"Idioma especificado: {language}")
        
        # Transcribir
        print("Iniciando transcripción...")
        result = model.transcribe(audio_file, **options)
        
        # Obtener texto
        text = result["text"].strip()
        
        # Guardar en archivo
        output_file = Path(audio_file).with_suffix(".txt")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(text)
        
        print(f"Transcripción guardada en: {output_file}")
        return text
        
    except Exception as e:
        print(f"Error durante la transcripción: {e}")
        return None

def main():
    """Función principal"""
    if len(sys.argv) < 2:
        print("Uso: python transcribir_simple.py <archivo_audio> [modelo] [idioma]")
        print("Ejemplos:")
        print("  python transcribir_simple.py audio.mp3")
        print("  python transcribir_simple.py audio.mp3 medium")
        print("  python transcribir_simple.py audio.mp3 base es")
        sys.exit(1)
    
    # Verificar FFmpeg
    check_ffmpeg()
    
    # Obtener argumentos
    audio_file = sys.argv[1]
    model_name = sys.argv[2] if len(sys.argv) > 2 else "base"
    language = sys.argv[3] if len(sys.argv) > 3 else None
    
    # Validar modelo
    valid_models = ["tiny", "base", "small", "medium", "large"]
    if model_name not in valid_models:
        print(f"Modelo inválido: {model_name}")
        print(f"Modelos válidos: {', '.join(valid_models)}")
        sys.exit(1)
    
    # Transcribir
    text = transcribe_audio(audio_file, model_name, language)
    
    if text:
        print("\n" + "="*50)
        print("TRANSCRIPCIÓN:")
        print("="*50)
        print(text)
        print("="*50)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()