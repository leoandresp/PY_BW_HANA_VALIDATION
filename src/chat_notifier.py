import requests
import json
from utils import handle_chat_error
from config.config_dev import *


@handle_chat_error
def send_message_to_chat(webhook_url: str, message: str)-> requests.Response:
    """Envia un mensaje a un chat"""
    headers = {
        'Content-Type': 'application/json; charset=UTF-8'
    }
    data = {
        'text': message
    }
    print("Enviando mensaje a chat")
    response = requests.post(webhook_url, headers=headers, data=json.dumps(data))
    return response

if __name__ == "__main__":
    response = send_message_to_chat(WEBHOOK_URL, "Hola mundo")
    print(response.json())

    