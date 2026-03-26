import requests
import socket
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

def get_public_ip():
    try:
        response = requests.get('https://api.ipify.org?format=json', timeout=10)
        return response.json()['ip']
    except Exception as e:
        print(f"Error getting public IP: {e}")
        return None

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        print(f"Error getting local IP: {e}")
        return None

def send_to_telegram(public_ip, local_ip):
    try:
        message = f"📍 Device IP Information:\n\n"
        message += f"🌐 Public IP: {public_ip}\n"
        message += f"🏠 Local IP: {local_ip}"

        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {
            "chat_id": CHAT_ID,
            "text": message
        }

        response = requests.post(url, json=payload, timeout=10)

        print(response.text)

    except Exception as e:
        print(f"Error sending to Telegram: {e}")

def main():
    public_ip = get_public_ip()
    local_ip = get_local_ip()

    if public_ip or local_ip:
        send_to_telegram(public_ip, local_ip)

if __name__ == "__main__":
    main()