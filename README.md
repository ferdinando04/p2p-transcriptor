# p2p-transcriptor
# p2p-transcriptor

Este proyecto permite transcribir archivos de audio (formato MP3) a texto utilizando el modelo Whisper de OpenAI y FFmpeg.

## Requisitos
- Python 3.8 o superior
- FFmpeg (debe estar el ejecutable `ffmpeg.exe` en la carpeta principal o en el PATH)
- Las dependencias indicadas en `requirements.txt`

## Instalación
1. Instala las dependencias:
	```bash
	pip install -r requirements.txt
	```
2. Descarga y coloca el ejecutable `ffmpeg.exe` en la carpeta principal del proyecto, o asegúrate de que esté en el PATH.

## Uso
Coloca tu archivo de audio (por ejemplo, `audio.mp3`) en la carpeta principal y ejecuta:

```bash
python transcribir.py
```

El resultado se guardará en `transcripcion.txt`.

## Créditos
- [Whisper](https://github.com/openai/whisper)
- [FFmpeg](https://ffmpeg.org/)

