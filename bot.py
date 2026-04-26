import discord
  import requests
  import re

  TOKEN = "MTQ5NzgyMDIwMTAwODUwMDg0Nw.GRlpHz.kDuK-kaTsVwuseilxlLhyEhvbaYlvV0yaDvSaY"
  CHANNEL_ID = 1497420567568191589
  PUSHCUT_URL = "https://api.pushcut.io/hcfj7mbm0sI_ytLFfbxHL/notifications/Civil%20nem%20tenta%20%F0%9F%9A%93%F0%9F%9A%A8"
  PUSHCUT_API_KEY = "CW8scB7pxTKbPJgcswJqAXdL"

  intents = discord.Intents.default()
  intents.message_content = True
  client = discord.Client(intents=intents)

  @client.event
  async def on_ready():
      print(f'Bot online: {client.user}')

  @client.event
  async def on_message(message):
      if message.channel.id != CHANNEL_ID:
          return

      texto = message.content or ''
      if not texto and message.embeds:
          for embed in message.embeds:
              texto += (embed.description or '') + '\n'
              for field in embed.fields:
                  texto += f"{field.name}\n{field.value}\n"

      match = re.search(r'R\$\s*[\d.,]+', texto)
      if match:
          valor = match.group(0)
          requests.post(
              PUSHCUT_URL,
              json={"title": "Nova Venda!", "text": valor},
              headers={"API-Key": PUSHCUT_API_KEY}
          )
          print(f"Pushcut enviado: {valor}")

  client.run(TOKEN)
