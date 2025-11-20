import sounddevice as sd
import wavio
import speech_recognition as sr
import tempfile
import os
from googletrans import Translator

def speech_to_text(language):
    # Grabar audio
    duracion = 4  # segundos
    fs = 44100
    audio = sd.rec(int(duracion * fs), samplerate=fs, channels=1, dtype='int16')
    sd.wait()

    # Crear un archivo de audio temporal
    temp_path = tempfile.gettempdir() + "/temp_audio.wav"
    wavio.write(temp_path, audio, fs, sampwidth=2)

    # Reconocer voz
    r = sr.Recognizer()
    with sr.AudioFile(temp_path) as source:
        data = r.record(source)
        text = r.recognize_google(data, language=language)

    # Borrar el archivo temporal
    os.remove(temp_path)

    return text
def traducir_texto():
    texto = speech_to_text("en_EN")
    t = Translator()
    traduccion = t.translate(texto,src="en",dest="es")
    with open("audio.txt","a")as file:
            file.write(traduccion.text + "\n")
    return traduccion.text