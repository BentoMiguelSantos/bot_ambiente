import discord
from discord.ext import commands
# A variável intents armazena as permissões do bot
intents = discord.Intents.default()
# Ativar a permissão para ler o conteúdo das mensagens
intents.message_content = True
# Criar um bot e passar as permissões
bot = commands.Bot(command_prefix='/', intents=intents)

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}, Digite azul, verde, amarelo ou vermelho para uma série de coisas reciclaveis. Lembrando que é necessário adicionar "/" antes da palavra para funcionar')

@bot.command()
async def azul(ctx):
    await ctx.send('A lixeira azul armazena coisas de papel como: Jornal, Revista, Caixa de papelão, Folha de caderno e Envelope')

@bot.command()
async def amarelo(ctx):
    await ctx.send('A lixeira amarela armazena coisas metalicas como: Lata de refrigerante, Lata de milho, Tampa de garrafa, Papel-alumínio limpo e Panela de alumínio')
    
@bot.command()
async def vermelho(ctx):
    await ctx.send('A lixeira vermelha armazena coisas de plástico como: Garrafa PET, Sacola plástica, Copo descartável, Embalagem de shampoo e Pote de margarina')
                   
@bot.command()
async def verde(ctx):
    await ctx.send('A lixeira verde armazena coisas de vidro como: Garrafa de vidro, Pote de conserva, Frasco de perfume, Copo de vidro e Vidro de geleia')

bot.run('TOKEN')
