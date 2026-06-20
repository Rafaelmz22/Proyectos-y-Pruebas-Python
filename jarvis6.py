import subprocess
import asyncio
import psutil
import json
import os
from difflib import get_close_matches

import speech_recognition as sr
import edge_tts
import pygame

# ─── CONFIG ───────────────────────────────────────────────────────────────────
VOZ = "en-GB-RyanNeural"
VELOCIDAD = "+25%"
AUDIO_FILE = os.path.join(os.path.dirname(__file__), "jarvis_audio.mp3")

APPS = {
    "youtube":       ("start https://www.youtube.com",                      "msedge.exe"),
    "spotify":       ("start spotify",                                      "Spotify.exe"),
    "navegador":     ("start msedge",                                       "msedge.exe"),
    "bloc de notas": ("start notepad",                                      "Notepad.exe"),
    "calculadora":   ("start calc",                                         "CalculatorApp.exe"),
    "gmail":         ("start msedge --new-window https://mail.google.com",  "msedge.exe"),
    "geometry dash": ("start steam://rungameid/322170",                     "GeometryDash.exe"),
    "steam":         ("start steam://open/main",                            "steam.exe"),
    "whatsapp":      ("start whatsapp:",                                    "WhatsApp.Root.exe"),
    "claude":        (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "cloud":         (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "clod":          (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "claud":         (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "chat gpt":      ("start https://chatgpt.com",                          "msedge.exe"),
    "visual studio": ("start code",                                         "Code.exe"),
    "github":        ("start https://github.com",                           "msedge.exe"),
    "git hub":       ("start https://github.com",                           "msedge.exe"),
    "githab":        ("start https://github.com",                           "msedge.exe"),
    "guithub":       ("start https://github.com",                           "msedge.exe"),
    "lithub":        ("start https://github.com",                           "msedge.exe"),
    "llithub":       ("start https://github.com",                           "msedge.exe"),
}

# ─── COMUNICACIÓN CON ELECTRON ────────────────────────────────────────────────
def send(event, data=""):
    msg = json.dumps({"event": event, "data": data})
    print(msg, flush=True)

# ─── TTS ──────────────────────────────────────────────────────────────────────
def hablar(texto):
    send("speaking", texto)
    asyncio.run(_tts(texto))
    pygame.mixer.init()
    pygame.mixer.music.load(AUDIO_FILE)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.quit()
    send("idle")

async def _tts(texto):
    communicate = edge_tts.Communicate(texto, VOZ, rate=VELOCIDAD)
    await communicate.save(AUDIO_FILE)

# ─── STT ──────────────────────────────────────────────────────────────────────
def escuchar():
    r = sr.Recognizer()
    r.energy_threshold = 250
    r.dynamic_energy_threshold = True
    r.pause_threshold = 0.7
    r.phrase_threshold = 0.2
    r.non_speaking_duration = 0.4

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.3)
        send("listening")
        try:
            audio = r.listen(source, timeout=6, phrase_time_limit=10)
        except sr.WaitTimeoutError:
            send("idle")
            return ""

    send("processing")

    # Intenta español primero
    try:
        texto = r.recognize_google(audio, language="es-ES").lower()
        send("heard", texto)
        return texto
    except sr.UnknownValueError:
        pass

    # Si no entiende en español, intenta inglés
    try:
        texto = r.recognize_google(audio, language="en-US").lower()
        send("heard", texto)
        return texto
    except sr.UnknownValueError:
        send("idle")
        return ""
    except sr.RequestError:
        send("error", "Connection error")
        return ""

# ─── LÓGICA DE APPS ───────────────────────────────────────────────────────────
def buscar_app(texto):
    texto = texto.lower().strip()
    for nombre in APPS:
        if nombre in texto:
            return nombre, APPS[nombre]
    matches = get_close_matches(texto, APPS.keys(), n=1, cutoff=0.6)
    if matches:
        return matches[0], APPS[matches[0]]
    return None, None

def abrir_app(nombre, comando):
    hablar(f"Right away, sir. Launching {nombre}.")
    subprocess.Popen(comando, shell=True)

def cerrar_app(nombre, proceso):
    cerrado = False
    for p in psutil.process_iter(['name']):
        try:
            if proceso.lower() == p.info['name'].lower():
                p.kill()
                cerrado = True
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass
    if cerrado:
        hablar(f"Done, sir. {nombre} has been closed.")
    else:
        hablar(f"{nombre} doesn't appear to be running, sir.")

def ejecutar_comando(comando):
    if not comando or "jarvis" not in comando:
        return True

    comando = comando[comando.index("jarvis") + len("jarvis"):].strip()

    if comando.startswith("abre") or comando.startswith("open"):
        accion = "abre"
        comando = comando.replace("abre", "", 1).replace("open", "", 1).strip()
    elif comando.startswith("cierra") or comando.startswith("close"):
        accion = "cierra"
        comando = comando.replace("cierra", "", 1).replace("close", "", 1).strip()
    elif "apaga" in comando or "apágate" in comando or "shutdown" in comando or "turn off" in comando:
        hablar("Of course, sir. Until next time.")
        send("quit")
        return False
    else:
        hablar("I'm afraid I didn't quite catch that, sir.")
        return True

    app_encontrada, datos_app = buscar_app(comando)
    if app_encontrada:
        cmd_abrir, proceso = datos_app
        if accion == "abre":
            abrir_app(app_encontrada, cmd_abrir)
        else:
            cerrar_app(app_encontrada, proceso)
    else:
        hablar("I don't recognize that application, sir. You may want to add it to my registry.")

    return True

# ─── MAIN ─────────────────────────────────────────────────────────────────────
def main():
    hablar("Good day, Mr. Martinez. All systems are online. How may I be of assistance?")
    activo = True
    while activo:
        texto = escuchar()
        activo = ejecutar_comando(texto)

if __name__ == "__main__":
    main()