import discord
from discord.ext import commands
import os
from pathlib import Path
from uuid import uuid4


# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("Hello!")

@bot.command()
async def bye(ctx):
    await ctx.send("Bye!")

@bot.command()
async def imagem(ctx):
    if not ctx.image.attachments:
        await ctx.send("Por favor, envie uma imagem junto com o comando.")
        return
 
    attachment = ctx.image.attachments[0]

    extensao = Path(attachment.filename).suffix.lower()
    extensoes_permitidas = ['.jpg', '.jpeg', '.png', '.gif', '.webp']

    if extensao not in extensoes_permitidas:
        await ctx.send("Por favor, envie uma imagem nos formatos JPG, JPEG, PNG, GIF ou WEBP.")
        return
    
    nome_unico = f'{uuid4()}{extensao}'
    
    await attachment.save(nome_unico)
    await ctx.send(f"Imagem salva como `{nome_unico}`!")

token = os.getenv("DISCORD_BOT_TOKEN")
if not token:
    raise RuntimeError("a variável de ambiente DISCORD_BOT_TOKEN não está definida.")


bot.run(token)