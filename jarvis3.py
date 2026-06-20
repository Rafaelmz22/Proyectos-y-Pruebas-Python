import speech_recognition as sr
import subprocess
import asyncio
import edge_tts
import pygame
import psutil
from difflib import get_close_matches

VOZ = "es-MX-JorgeNeural"
VELOCIDAD = "+20%"

APPS = {
    "spotify":        ("start spotify",                                       "Spotify.exe"),
    "navegador":      ("start msedge",                                        "msedge.exe"),
    "bloc de notas":  ("start notepad",                                       "Notepad.exe"),
    "calculadora":    ("start calc",                                          "CalculatorApp.exe"),
    "gmail":          ("start msedge --new-window https://mail.google.com",   "msedge.exe"),
    "geometry dash":  ("start steam://rungameid/322170",                      "GeometryDash.exe"),
    "steam":          ("start steam://open/main",                             "steam.exe"),
    "whatsapp":       ("start whatsapp:",                                     "WhatsApp.Root.exe"),

    # Variantes de Claude
    "claude":         (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "cloud":          (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "clod":           (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),
    "claud":          (r"start C:\Users\rafae\AppData\Local\AnthropicClaude\app-1.4758.0\claude.exe", "claude.exe"),

    "chat gpt":       ("start https://chatgpt.com",                           "msedge.exe"),
    "visual studio":  ("start code",                                          "Code.exe"),

    # Variantes de GitHub
    "github":         ("start https://github.com",                            "msedge.exe"),
    "git hub":        ("start https://github.com",                            "msedge.exe"),
    "githab":         ("start https://github.com",                            "msedge.exe"),
    "guithub":        ("start https://github.com",                            "msedge.exe"),
    "guijab":         ("start https://github.com",                            "msedge.exe"),
    "lithub":         ("start https://github.com",                            "msedge.exe"),
    "llithub":        ("start https://github.com",                            "msedge.exe"),
    "guithab":        ("start https://github.com",                            "msedge.exe"),
}

def buscar_app(texto):
    """Busca una app por nombre exacto o por similitud fonética."""
    texto = texto.lower().strip()
    # Primero busca coincidencia exacta dentro del texto (como antes)
    for nombre in APPS:
        if nombre in texto:
            return nombre, APPS[nombre]
    # Si no, busca la palabra más parecida con difflib
    matches = get_close_matches(texto, APPS.keys(), n=1, cutoff=0.6)
    if matches:
        return matches[0], APPS[matches[0]]
    return None, None

async def hablar_async(texto):
    communicate = edge_tts.Communicate(texto, VOZ, rate=VELOCIDAD)
    await communicate.save("jarvis_audio.mp3")

def hablar(texto):
    print(f"Jarvis: {texto}")
    asyncio.run(hablar_async(texto))
    pygame.mixer.init()
    pygame.mixer.music.load("jarvis_audio.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.quit()

def escuchar():
    r = sr.Recognizer()
    r.energy_threshold = 300
    r.dynamic_energy_threshold = False
    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=0.5)
        print("Escuchando...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            return ""
    try:
        texto = r.recognize_google(audio, language="es-ES").lower()
        print(f"Escuché: {texto}")
        return texto
    except sr.UnknownValueError:
        return ""
    except sr.RequestError:
        print("Error de conexión con Google")
        return ""

def abrir_app(nombre, comando):
    hablar(f"Abriendo {nombre} señor")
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
        hablar(f"Cerrando {nombre} señor")
    else:
        hablar(f"{nombre} no estaba abierto señor")

def ejecutar_comando(comando):
    if not comando or "jarvis" not in comando:
        return True

    comando = comando.replace("jarvis", "").strip()

    if comando.startswith("abre"):
        accion = "abre"
        comando = comando.replace("abre", "").strip()
    elif comando.startswith("cierra"):
        accion = "cierra"
        comando = comando.replace("cierra", "").strip()
    elif "apaga" in comando or "apágate" in comando:
        hablar("Hasta luego señor Martinez")
        return False
    else:
        hablar("No entendí ese comando señor")
        return True

    app_encontrada, datos_app = buscar_app(comando)

    if app_encontrada:
        cmd_abrir, proceso = datos_app
        if accion == "abre":
            abrir_app(app_encontrada, cmd_abrir)
        else:
            cerrar_app(app_encontrada, proceso)
    else:
        hablar("No conozco esa aplicación señor")

    return True

def main():
    hablar("Hola, soy Jarvis tu asistente personal. ¿En qué le puedo ayudar hoy señor Martinez?")
    activo = True
    while activo:
        texto = escuchar()
        activo = ejecutar_comando(texto)

if __name__ == "__main__":
    main()