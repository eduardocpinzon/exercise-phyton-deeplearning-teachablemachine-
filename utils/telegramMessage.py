import os

import requests

BASE_URL = "https://api.telegram.org/bot"
TOKEN_DO_BOT = os.environ["TELEGRAM_TOKEN"]
SEU_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

def enviar_mensagem_telegram(mensagem):
    """
    Envia uma mensagem de texto para um chat do Telegram usando o bot.
    """
    try:
        # URL da API do Telegram para enviar mensagens
        url = f"{BASE_URL}{TOKEN_DO_BOT}/sendMessage"

        # Parâmetros da mensagem (chat_id e o texto)
        payload = {
            'chat_id': SEU_CHAT_ID,
            'text': mensagem,
            'parse_mode': 'Markdown'  # Opcional: para formatar o texto com negrito, itálico, etc.
        }

        # Faz a requisição POST para a API
        response = requests.post(url, data=payload)

        # Converte a resposta para JSON para verificar se tudo correu bem
        response_json = response.json()

        if response_json['ok']:
            print("Mensagem enviada com sucesso!")
        else:
            print(f"Falha ao enviar mensagem: {response_json['description']}")

    except Exception as e:
        print(f"Ocorreu um erro: {e}")


# --- CONFIGURAÇÃO ---

# Mensagem que você quer enviar
# Você pode usar formatação Markdown: *negrito*, _itálico_, `código`
mensagem_para_enviar = "Olá do meu script Python! 🐍\nEste é um teste de *notificação*."

# --- EXECUÇÃO ---
if __name__ == "__main__":
    #print(os.environ["TELEGRAM_TOKEN"])
    enviar_mensagem_telegram(TOKEN_DO_BOT, SEU_CHAT_ID, mensagem_para_enviar)