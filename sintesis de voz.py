import speech_recognition as sr
import subprocess
import asyncio
import edge_tts
import pygame
import os

VOZ = "es-MX-JorgeNeural"
VELOCIDAD = "+20%"  # ← ajustá este número, más alto = más rápido

async def hablar_async(texto):
    communicate = edge_tts.Communicate(texto, VOZ, rate=VELOCIDAD)
    await communicate.save("jarvis_audio.mp3")

def hablar(texto):
    print(f"Jarvis: {texto}")
    asyncio.run(hablar_async(texto))  # genera el audio
    pygame.mixer.init()
    pygame.mixer.music.load("jarvis_audio.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():  # espera a que termine
        pygame.time.Clock().tick(10)
    pygame.mixer.quit()

def escuchar():
    r = sr.Recognizer()
    r.energy_threshold = 300  # ← agregá esta línea (default es 300, bajalo a 200 si sigue sin escuchar)
    r.dynamic_energy_threshold = False  # ← esto evita que se auto-ajuste mal
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Escuchando...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            return ""
    try:
        return r.recognize_google(audio, language="es-ES").lower()
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Error de conexión con Google")
        return ""

def abrir(comando_shell):
    subprocess.Popen(comando_shell, shell=True)

def ejecutar_comando(comando):
    if not comando:
        return True

    if "jarvis" not in comando:
        return True

    comando = comando.replace("jarvis", "").strip()

    if "abre spotify" in comando:
        hablar("Abriendo Spotify ")
        abrir("start spotify")
    elif "abre navegador" in comando or "abre edge" in comando:
        hablar("Abriendo Microsoft Edge")
        abrir("start msedge")
    elif "abre bloc de notas" in comando:
        hablar("Abriendo el bloc de notas")
        abrir("start notepad")
    elif "apaga" in comando or "apágate" in comando or "cierra" in comando:
        hablar("Hasta luego señor martinez")
        return False
    else:
        hablar("No entendí ese comando, señor")

    return True
    
def main():
    hablar("Hola, soy Jarvis tu asistente personal. ¿En qué le puedo ayudar hoy señor martinez?")
    activo = True
    while activo:
        texto = escuchar()
        activo = ejecutar_comando(texto)

if __name__ == "__main__":
    main()