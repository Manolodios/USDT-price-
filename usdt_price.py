import requests
import json

def get_usdt_price():
    """
    Obtiene el precio actual de USDT en VES usando la API P2P de Binance.
    """
    try:
        # Usar API P2P de Binance para precio USDT/VES
        url = "https://p2p.binance.com/bapi/c2c/v2/friendly/c2c/adv/search"
        payload = {
            "page": 1,
            "rows": 1,
            "payTypes": [],
            "asset": "USDT",
            "tradeType": "BUY",
            "fiat": "VES"
        }
        headers = {"Content-Type": "application/json"}
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        if data['data'] and len(data['data']) > 0:
            price = float(data['data'][0]['adv']['price'])
            return f"El precio actual de USDT en Binance P2P es: {price:.2f} VES"
        else:
            return "No se encontraron ofertas en Binance P2P."
    except requests.exceptions.RequestException as e:
        return f"Error al obtener el precio: {e}"
    except (KeyError, ValueError) as e:
        return f"Error al procesar la respuesta: {e}"

if __name__ == "__main__":
    print(get_usdt_price())