import discord
from discord.ext import commands
import asyncio
from utils.unidades import filtrar_unidades, verificar_base_de_dados
from utils.user import Paciente, carregar_db, salvar_no_arquivo
from utils.main import scraping_sisreg
import os
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    channel = bot.get_channel(CHANNEL_ID)
    await channel.send("Olá! O Bot do sisreg está pronto para uso!!")

@bot.command()
async def cadastrar(ctx):
    def check(m):
        return m.author == ctx.author and m.channel == ctx.channel

    user_id = str(ctx.author.id) # ID UNICO DO USUARIO
    
    # Nome do paciente
    await ctx.send("Qual o **nome completo** do paciente?")
    try:
        msg_nome = await bot.wait_for('message', check=check, timeout=60.0)
        nome_paciente = msg_nome.content.strip()
    except asyncio.TimeoutError:
        return await ctx.send("Tempo esgotado. Por favor, tente o comando novamente.")

    # Lista de postos separados por virgula
    await ctx.send(f"Entendido! Agora, quais **unidades de saúde** você quer monitorar para **{nome_paciente}**?\n"
                   "*(Digite os nomes separados por vírgula)*")
    try:
        msg_postos = await bot.wait_for('message', check=check, timeout=120.0)
        lista_bruta = msg_postos.content
    except asyncio.TimeoutError:
        return await ctx.send("Tempo esgotado. Cadastro cancelado.")
    
    # Converte o nome dos postos (aceita parte de string + minusculo)
    nomes_postos = [p.strip() for p in lista_bruta.split(",")]
    postos_validados = []
    for p in nomes_postos:
        oficial = filtrar_unidades(p)
        if oficial:
            postos_validados.append(oficial)

    if not postos_validados:
        return await ctx.send("Não consegui validar nenhuma unidade. Cadastro cancelado.")
    
    # Salvando num json
    novo_user = Paciente(nome_completo=nome_paciente, postos=postos_validados)
    salvar_no_arquivo(id_dc=user_id, paciente=novo_user)

    # um feedbakc pro usuario
    await ctx.send(f"**Tudo pronto!**\nPaciente: **{nome_paciente}**\n"
                   f"Unidades monitoradas: {', '.join(postos_validados)}")


@bot.command()
async def consulta(ctx):
    user_id = str(ctx.author.id)
    db = carregar_db() # Carrega o banco de dados a lista de pacientes cadastrados pelo autor

    if not db or user_id not in db:
        return await ctx.send("Você ainda não tem pacientes cadastrados.")
    
    lista_pacientes = db[user_id]
    await ctx.send(f"📋 Iniciando consulta de {len(lista_pacientes)} paciente(s)...")

    async with ctx.typing():
        for paciente in lista_pacientes:
            nome = paciente['nome']
            postos = paciente['postos']

            await ctx.send(f"🔎 Checando **{nome}**...")

            for posto in postos:
                textos = await scraping_sisreg(nome, posto)
                for texto in textos:
                    await ctx.send(f"{texto}")

if __name__ == "__main__":
    verificar_base_de_dados() # verifica se ele gerou o txt com o nome de todas as unidades de saude com base no select do site
    bot.run(os.getenv("TOKEN"))

