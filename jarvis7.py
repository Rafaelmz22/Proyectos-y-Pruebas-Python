import subprocess
import asyncio
import psutil
import json
import os
import re
from difflib import get_close_matches

import speech_recognition as sr
import edge_tts
import pygame
from groq import Groq

# ─── CONFIG ───────────────────────────────────────────────────────────────────
VOZ = "en-GB-RyanNeural"
VELOCIDAD = "+15%"
AUDIO_FILE = os.path.join(os.path.dirname(__file__), "jarvis_audio.mp3")
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")

APPS = {
    "youtube":       ("start https://www.youtube.com",                      "msedge.exe"),
    "spotify":       ("start spotify",                                      "Spotify.exe"),
    "navegador":     ("start msedge",                                       "msedge.exe"),
    "bloc de notas": ("start notepad",                                      "Notepad.exe"),
    "notepad":       ("start notepad",                                      "Notepad.exe"),
    "calculadora":   ("start calc",                                         "CalculatorApp.exe"),
    "calculator":    ("start calc",                                         "CalculatorApp.exe"),
    "gmail":         ("start msedge --new-window https://mail.google.com",  "msedge.exe"),
    "geometry dash": ("start steam://rungameid/322170",                     "GeometryDash.exe"),
    "steam":         ("start steam://open/main",                            "steam.exe"),
    "whatsapp":      ("start whatsapp:",                                    "WhatsApp.Root.exe"),
    "claude":        (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "cloud":         (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "clod":          (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "claud":         (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "chat gpt":      ("start https://chatgpt.com",                          "msedge.exe"),
    "chatgpt":       ("start https://chatgpt.com",                          "msedge.exe"),
    "visual studio": ("start code",                                         "Code.exe"),
    "github":        ("start https://github.com",                           "msedge.exe"),
    "git hub":       ("start https://github.com",                           "msedge.exe"),
    "githab":        ("start https://github.com",                           "msedge.exe"),
    "guithub":       ("start https://github.com",                           "msedge.exe"),
    "lithub":        ("start https://github.com",                           "msedge.exe"),
    "llithub":       ("start https://github.com",                           "msedge.exe"),
}

APPS_LIST = ", ".join(APPS.keys())

SYSTEM_PROMPT = f"""You are JARVIS, a sophisticated AI assistant for Mr. Martinez.
Interpret the user's voice command and return ONLY a valid JSON object, no markdown, no explanation.

Available apps: {APPS_LIST}

JSON format:
{{"accion": "abrir" | "cerrar" | "hablar" | "salir", "app": "app_name_or_null", "respuesta": "what jarvis says in formal english"}}

Rules:
- "abrir" = user wants to open an app
- "cerrar" = user wants to close an app
- "salir" = user wants to shut down jarvis
- "hablar" = anything else (questions, greetings, conversation)
- "app" must match one of the available apps exactly (lowercase), or null
- "respuesta" must ALWAYS be formal English using "sir" or "Mr. Martinez"
- Understand both Spanish and English input
- Keep responses concise and elegant"""

# ─── COMUNICACIÓN CON ELECTRON ────────────────────────────────────────────────
def send(event, data=""):
    msg = json.dumps({"event": event, "data": data})
    print(msg, flush=True)

# ─── TTS ──────────────────────────────────────────────────────────────────────
def hablar(texto):
    # Limpia caracteres problemáticos
    texto = texto.encode('ascii', 'ignore').decode('ascii')
    if not texto.strip():
        texto = "Understood, sir."
    send("speaking", texto)
    asyncio.run(_tts(texto))
    pygame.mixer.init()
    pygame.mixer.music.load(AUDIO_FILE)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.quit()
    send("idle")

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

    try:
        texto = r.recognize_google(audio, language="es-ES").lower()
        send("heard", texto)
        return texto
    except sr.UnknownValueError:
        pass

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
def buscar_app(nombre):
    nombre = nombre.lower().strip() if nombre else ""
    if nombre in APPS:
        return nombre, APPS[nombre]
    matches = get_close_matches(nombre, APPS.keys(), n=1, cutoff=0.6)
    if matches:
        return matches[0], APPS[matches[0]]
    return None, None

def abrir_app(nombre, comando):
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
    return cerrado

# ─── GROQ AI ──────────────────────────────────────────────────────────────────
def consultar_ia(texto):
    try:
        client = Groq(api_key=GROQ_API_KEY)
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": texto}
            ],
            max_tokens=256,
            temperature=0.1
        )
        raw = response.choices[0].message.content.strip()
        raw = re.sub(r"```json|```", "", raw).strip()
        return json.loads(raw)
    except Exception:
        return None

# ─── EJECUTAR COMANDO ─────────────────────────────────────────────────────────
def ejecutar_comando(comando):
    if not comando or "jarvis" not in comando:
        return True

    comando = comando[comando.index("jarvis") + len("jarvis"):].strip()
    if not comando:
        hablar("Yes, sir? How may I assist you?")
        return True

    resultado = consultar_ia(comando)

    if resultado is None:
        hablar("I'm afraid I encountered an issue processing that request, sir.")
        return True

    accion    = resultado.get("accion", "hablar")
    app_name  = resultado.get("app")
    respuesta = resultado.get("respuesta", "Understood, sir.")

    if accion == "salir":
        hablar(respuesta)
        send("quit")
        return False

    elif accion == "abrir":
        nombre_encontrado, datos_app = buscar_app(app_name)
        if nombre_encontrado:
            hablar(respuesta)
            abrir_app(nombre_encontrado, datos_app[0])
        else:
            hablar(f"I'm afraid I don't have {app_name} in my registry, sir.")

    elif accion == "cerrar":
        nombre_encontrado, datos_app = buscar_app(app_name)
        if nombre_encontrado:
            cerrado = cerrar_app(nombre_encontrado, datos_app[1])
            if cerrado:
                hablar(respuesta)
            else:
                hablar(f"{app_name.capitalize()} doesn't appear to be running, sir.")
        else:
            hablar(f"I'm afraid I don't have {app_name} in my registry, sir.")

    else:
        hablar(respuesta)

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