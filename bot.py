def responder(texto):
    pregunta = texto.casefold().strip()
    if pregunta.startswith("/start"):
        return "Hola. Escribe horario o contacto."
    if "horario" in pregunta:
        return "Atendemos de lunes a viernes, de 9 a 17 h."
    if "contacto" in pregunta:
        return "Escribe a contacto@example.com."
    return None


import json
import os
from urllib.parse import urlencode
from urllib.request import Request, urlopen

def responder_con_ia(texto):
    respuesta = responder(texto)
    if respuesta is not None:
        return respuesta
    instrucciones = (
        "Clasifica la consulta como horario, contacto o humano. "
        "Devuelve únicamente una de esas tres palabras."
    )
    carga = json.dumps({
        "model": os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
        "instructions": instrucciones,
        "input": texto,
        "store": False,
    }).encode()
    clave = os.environ.get("OPENAI_API_KEY")
    if not clave:
        return "Consulta al equipo."
    solicitud = Request(
        "https://api.openai.com/v1/responses", data=carga,
        headers={
            "Authorization": f"Bearer {clave}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urlopen(solicitud, timeout=20) as respuesta_api:
            resultado = json.load(respuesta_api)
        partes = [
            c["text"] for item in resultado.get("output", [])
            for c in item.get("content", [])
            if c.get("type") == "output_text"
        ]
        intent = " ".join(partes).strip().casefold()
        if intent in {"horario", "contacto"}:
            return responder(intent)
    except (OSError, ValueError, KeyError):
        pass
    return "No puedo resolver esta consulta. Escribe contacto para hablar con el equipo."


def llamar(metodo, datos):
    token = os.environ["TELEGRAM_BOT_TOKEN"]
    url = f"https://api.telegram.org/bot{token}/{metodo}"
    with urlopen(url, data=urlencode(datos).encode(), timeout=35) as respuesta:
        resultado = json.load(respuesta)
    if not resultado["ok"]:
        raise RuntimeError("Telegram rechazó la solicitud")
    return resultado["result"]


def main():
    actualizaciones = llamar("getUpdates", {"timeout": 20, "allowed_updates": '["message"]'})
    for actualizacion in actualizaciones:
        mensaje = actualizacion.get("message", {})
        if "text" in mensaje and "chat" in mensaje:
            llamar("sendMessage", {
                "chat_id": mensaje["chat"]["id"],
                "text": responder_con_ia(mensaje["text"])
            })

if __name__ == "__main__":
    main()
