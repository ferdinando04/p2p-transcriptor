#!/usr/bin/env python3
"""
Script de Transcripción de Audio
Utiliza OpenAI Whisper para transcribir archivos de audio a texto
"""

import os
import sys
import argparse
import whisper
import shutil
from pathlib import Path
from typing import Optional, List
import logging

# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class AudioTranscriber:
    """Clase para manejar la transcripción de archivos de audio"""
    
    def __init__(self, model_name: str = "base"):
        """
        Inicializar el transcriptor
        
        Args:
            model_name: Nombre del modelo Whisper a usar (tiny, base, small, medium, large)
        """
        self.model_name = model_name
        self.model = None
        self._check_ffmpeg()
        
    def _check_ffmpeg(self):
        """Verificar que FFmpeg esté disponible"""
        ffmpeg_path = shutil.which("ffmpeg")
        if not ffmpeg_path:
            # Buscar ffmpeg en el directorio actual
            current_dir = Path.cwd()
            ffmpeg_exe = current_dir / "ffmpeg"
            ffmpeg_exe_win = current_dir / "ffmpeg.exe"
            
            if ffmpeg_exe.exists():
                os.environ["PATH"] = str(current_dir) + os.pathsep + os.environ.get("PATH", "")
                logger.info(f"FFmpeg encontrado en: {ffmpeg_exe}")
            elif ffmpeg_exe_win.exists():
                os.environ["PATH"] = str(current_dir) + os.pathsep + os.environ.get("PATH", "")
                logger.info(f"FFmpeg encontrado en: {ffmpeg_exe_win}")
            else:
                raise FileNotFoundError(
                    "FFmpeg no encontrado. Por favor instala FFmpeg y asegúrate de que esté en el PATH, "
                    "o coloca el ejecutable en el directorio actual."
                )
        else:
            logger.info(f"FFmpeg encontrado en: {ffmpeg_path}")
    
    def load_model(self):
        """Cargar el modelo Whisper"""
        try:
            logger.info(f"Cargando modelo Whisper: {self.model_name}")
            self.model = whisper.load_model(self.model_name)
            logger.info("Modelo cargado exitosamente")
        except Exception as e:
            logger.error(f"Error al cargar el modelo: {e}")
            raise
    
    def transcribe_file(self, audio_path: str, output_path: Optional[str] = None, 
                       language: Optional[str] = None, task: str = "transcribe") -> str:
        """
        Transcribir un archivo de audio
        
        Args:
            audio_path: Ruta al archivo de audio
            output_path: Ruta de salida para la transcripción (opcional)
            language: Idioma del audio (opcional, ej: 'es', 'en', 'fr')
            task: Tipo de tarea ('transcribe' o 'translate')
            
        Returns:
            Texto transcrito
        """
        if not self.model:
            self.load_model()
        
        audio_file = Path(audio_path)
        if not audio_file.exists():
            raise FileNotFoundError(f"Archivo de audio no encontrado: {audio_path}")
        
        logger.info(f"Transcribiendo archivo: {audio_file}")
        
        try:
            # Opciones de transcripción
            options = {
                "task": task,
                "verbose": True
            }
            
            if language:
                options["language"] = language
                logger.info(f"Idioma especificado: {language}")
            
            # Realizar transcripción
            result = self.model.transcribe(str(audio_file), **options)
            transcribed_text = result["text"].strip()
            
            # Guardar resultado
            if output_path:
                output_file = Path(output_path)
                output_file.parent.mkdir(parents=True, exist_ok=True)
                
                with open(output_file, "w", encoding="utf-8") as f:
                    f.write(transcribed_text)
                
                logger.info(f"Transcripción guardada en: {output_file}")
            else:
                # Generar nombre de archivo por defecto
                default_output = audio_file.with_suffix(".txt")
                with open(default_output, "w", encoding="utf-8") as f:
                    f.write(transcribed_text)
                logger.info(f"Transcripción guardada en: {default_output}")
            
            return transcribed_text
            
        except Exception as e:
            logger.error(f"Error durante la transcripción: {e}")
            raise
    
    def transcribe_directory(self, input_dir: str, output_dir: Optional[str] = None,
                           extensions: List[str] = None, **kwargs) -> List[str]:
        """
        Transcribir todos los archivos de audio en un directorio
        
        Args:
            input_dir: Directorio con archivos de audio
            output_dir: Directorio de salida (opcional)
            extensions: Extensiones de archivo a procesar
            **kwargs: Argumentos adicionales para transcribe_file
            
        Returns:
            Lista de textos transcritos
        """
        if extensions is None:
            extensions = ['.mp3', '.wav', '.m4a', '.flac', '.ogg', '.aac']
        
        input_path = Path(input_dir)
        if not input_path.exists():
            raise FileNotFoundError(f"Directorio no encontrado: {input_dir}")
        
        audio_files = []
        for ext in extensions:
            audio_files.extend(input_path.glob(f"*{ext}"))
            audio_files.extend(input_path.glob(f"*{ext.upper()}"))
        
        if not audio_files:
            logger.warning(f"No se encontraron archivos de audio en: {input_dir}")
            return []
        
        logger.info(f"Encontrados {len(audio_files)} archivos de audio")
        
        results = []
        for audio_file in audio_files:
            try:
                if output_dir:
                    output_file = Path(output_dir) / f"{audio_file.stem}.txt"
                else:
                    output_file = audio_file.with_suffix(".txt")
                
                text = self.transcribe_file(str(audio_file), str(output_file), **kwargs)
                results.append(text)
                
            except Exception as e:
                logger.error(f"Error procesando {audio_file}: {e}")
                continue
        
        return results

def main():
    """Función principal"""
    parser = argparse.ArgumentParser(
        description="Transcripción de archivos de audio usando OpenAI Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python transcribir.py audio.mp3
  python transcribir.py audio.mp3 -o transcripcion.txt
  python transcribir.py audio.mp3 -m medium -l es
  python transcribir.py audio.mp3 --task translate
  python transcribir.py /ruta/audio/ -d
        """
    )
    
    parser.add_argument("input", help="Archivo de audio o directorio a transcribir")
    parser.add_argument("-o", "--output", help="Archivo de salida para la transcripción")
    parser.add_argument("-m", "--model", default="base", 
                       choices=["tiny", "base", "small", "medium", "large"],
                       help="Modelo Whisper a usar (default: base)")
    parser.add_argument("-l", "--language", help="Idioma del audio (ej: es, en, fr)")
    parser.add_argument("--task", default="transcribe", choices=["transcribe", "translate"],
                       help="Tarea a realizar (default: transcribe)")
    parser.add_argument("-d", "--directory", action="store_true",
                       help="Procesar directorio completo")
    parser.add_argument("--output-dir", help="Directorio de salida para transcripciones")
    parser.add_argument("--extensions", nargs="+", 
                       default=[".mp3", ".wav", ".m4a", ".flac", ".ogg", ".aac"],
                       help="Extensiones de archivo a procesar")
    parser.add_argument("-v", "--verbose", action="store_true", help="Modo verbose")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        # Crear transcriptor
        transcriber = AudioTranscriber(model_name=args.model)
        
        if args.directory or Path(args.input).is_dir():
            # Procesar directorio
            results = transcriber.transcribe_directory(
                args.input,
                output_dir=args.output_dir,
                extensions=args.extensions,
                language=args.language,
                task=args.task
            )
            print(f"\nSe procesaron {len(results)} archivos exitosamente.")
            
        else:
            # Procesar archivo individual
            text = transcriber.transcribe_file(
                args.input,
                output_path=args.output,
                language=args.language,
                task=args.task
            )
            
            print("\nTranscripción completada!")
            print("=" * 50)
            print(text)
            print("=" * 50)
    
    except KeyboardInterrupt:
        print("\nOperación cancelada por el usuario.")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
