# neurona.py — Chatbot simple de pfSense
RESPUESTAS = {
    "bloquear facebook": "En SquidGuard → Target categories → 'facebook' con: facebook.com, *.facebook.com, fbcdn.net, *.fbcdn.net → Common ACL: facebook=deny.",
    "permitir messenger": "Crea categoría 'messenger' con: messenger.com, *.messenger.com, m.me, edge-mqtt.facebook.com. En Common ACL: messenger=whitelist antes de facebook=deny.",
    "bloquear whatsapp": "Target 'whatsapp' con: whatsapp.com, web.whatsapp.com, *.whatsapp.net → en Common ACL: whatsapp=deny.",
    "lista blanca": "En SquidGuard o Squid Proxy Server → whitelist con tus dominios. En Common ACL: whitelist=whitelist y Default access=deny.",
    "gestionar movil": "Conecta tu celular al WiFi que cuelga de la LAN de pfSense (router en modo AP, DHCP de pfSense). Luego accede a https://192.168.50.1.",
    "red fisica o virtual": "En laboratorio se usa red virtual (VirtualBox/VMWare). En producción: pfSense en miniPC/servidor con 2 NICs y un AP en LAN.",
    "activar dhcp": "En la consola de pfSense (opción 2) habilita DHCP en LAN. Ejemplo: rango 192.168.50.100 a 192.168.50.200.",
    "instalar certificado": "System→Cert Manager→CAs → Add Internal CA. Luego crea un Server Cert y en Squid habilita SSL/MITM. Exporta el .crt e instálalo en los clientes.",
    "forzar dns": "Firewall → NAT → Port Forward → redirige puerto 53 (UDP/TCP) a la IP LAN de pfSense. Así todo DNS pasa por pfSense.",
    "dnsbl": "Con pfBlockerNG → DNSBL bloqueas dominios enteros (ej: facebook.com). Es rápido, pero no distingue Messenger; para eso es mejor SquidGuard.",
    "reiniciar servicio": "Si un cambio no aplica, ve a Status → Services y reinicia squid o squidGuard.",
    "exportar ca": "En System→Cert Manager exporta la CA (.crt) y en Ubuntu/Firefox la importas en Autoridades de confianza.",
    "problema acceso movil": "Si no entras desde celular: revisa que el router esté en modo AP (DHCP apagado) y pfSense LAN sea tu gateway.",
    "orden reglas": "En SquidGuard, Common ACL → whitelist primero, luego blacklists, al final default access deny."
}

def neurona(pregunta: str) -> str:
    q = pregunta.lower().strip()
    # Coincidencia por palabras clave
    for clave, resp in RESPUESTAS.items():
        if all(token in q for token in clave.split()):
            return resp
    # Búsqueda flexible
    for clave, resp in RESPUESTAS.items():
        if any(t in q for t in clave.split()):
            return resp
    return "No tengo esa respuesta todavía. Intenta con: bloquear facebook, permitir messenger, lista blanca, bloquear whatsapp, gestionar movil, certificado ssl."

if __name__ == "__main__":
    print("Neurona pfSense lista. Escribe tu duda (Ctrl+C para salir).")
    while True:
        try:
            pregunta = input("Tú: ")
            print("Neurona:", neurona(pregunta))
        except (KeyboardInterrupt, EOFError):
            print("\n¡Adios")
            break
