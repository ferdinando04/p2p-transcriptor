
import os
import whisper
import shutil

# Verificar si ffmpeg está en el PATH
ffmpeg_in_path = shutil.which("ffmpeg")

# Si no está en el PATH, buscar ffmpeg.exe en la carpeta actual
if not ffmpeg_in_path:
    local_ffmpeg = os.path.join(os.getcwd(), "ffmpeg.exe")
    if os.path.exists(local_ffmpeg):
        os.environ["PATH"] += os.pathsep + os.getcwd()
    else:
        raise FileNotFoundError("No se encontró ffmpeg.exe en la carpeta actual ni en el PATH. Descarga FFmpeg y colócalo aquí.")

# Cargar el modelo Whisper
model = whisper.load_model("base")

# Transcribir el audio
result = model.transcribe("audio.mp3")

# Guardar la transcripción en un archivo de texto
with open("transcripcion.txt", "w", encoding="utf-8") as f:
    f.write(result["text"])

print("Transcripción completada. Revisa el archivo transcripcion.txt.")
