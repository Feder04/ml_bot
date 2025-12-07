import requests
import time
import telebot

TELEGRAM_TOKEN = "8555930002:AAHAJz8r6eCl3IDUYPynpRSDMDbDTSohnWo"
CHAT_ID = "8372693525"
UMBRAL_DESCUENTO = 0.50

bot = telebot.TeleBot(TELEGRAM_TOKEN)

def enviar_alerta(titulo, precio, url):
    mensaje = f"⚠️ POSIBLE ERROR DE PRECIO\n\n{titulo}\n${precio}\n{url}"
    bot.send_message(CHAT_ID, mensaje)

def obtener_productos():
    url = "https://api.mercadolibre.com/sites/MLA/search?q="
    r = requests.get(url)
    return r.json().get("results", [])

def precio_promedio(items):
    precios = [p["price"] for p in items if "price" in p]
    return sum(precios) / len(precios) if precios else 0

if __name__ == "__main__":
    bot.send_message(CHAT_ID, "Bot de Mercado Libre iniciado.")
    while True:
        productos = obtener_productos()
        if len(productos) > 5:
            prom = precio_promedio(productos)
            for p in productos:
                precio = p["price"]
                if precio < prom * (1 - UMBRAL_DESCUENTO):
                    enviar_alerta(p["title"], precio, p["permalink"])
        time.sleep(60)
        
