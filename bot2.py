import discord
import random
from discord.ext import commands

from bot_logic import gen_pass

from bot_logic import caraoucoroa

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Fizemos login como {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send("Hello!")

@bot.command()
async def bye(ctx):
    await ctx.send("\U0001f642")

@bot.command()
async def melhorjogo(ctx):
    await ctx.send("hollow knight")

@bot.command()
async def gerarsenha(ctx , tamanho = 10):
    senha = gen_pass(tamanho)
    await ctx.send(f"Senha gerada: {senha}")

@bot.command()
async def caraoucoroa(ctx):
    await ctx.send(caraoucoroa())   

@bot.command()
async def pedrapapeltesoura(ctx , player):
    comp = random.randint(1,3)
    
    if comp == 1:
        comp = "pedra"
    if comp == 2:
        comp = "tesoura"
    if comp == 3:
        comp = "papel"
    
    if (player == "pedra" and comp == "tesoura") or (player == "tesoura" and comp == "papel") or (player == "papel" and comp == "pedra") :
        await ctx.send(f"{comp} - O jogador ganhou!")
            
    elif player == comp :
        await ctx.send(f"{comp} - Empate!")
    
    else:
        await ctx.send(f"{comp} - O computador ganhou!")
@bot.command()
async def meme(ctx):
    lista_de_imagens = os.listdir("images") # images é a pasta de armazenamento dos memes 
    sortear_imagem = random.choice(lista_de_imagens)
    with open("images/" + sortear_imagem, 'rb') as f:
        #Vamos armazenar o arquivo convertido da biblioteca do Discord nesta variável!
        picture = discord.File(f)
    # Podemos então enviar esse arquivo como um parâmetro
    await ctx.send(file=picture)

def get_pikachu_image_url():    
    url = 'https://pokeapi.co/api/v2/pokemon/25'  # URL da API para o Pokémon Pikachu
    res = requests.get(url)
    data = res.json()
    return data['sprites']['front_default']  # Retorna a URL da imagem do Pokémon

@bot.command("pikachu")
async def pikachu(ctx):
    '''Uma vez que chamamos o comando pikachu, o programa chama a função get_pikachu_image_url '''
    image_url = get_pikachu_image_url()
    await ctx.send(image_url)

@bot.command()
async def echo(ctx, *, message):
    await ctx.send(message)

@bot.command()
async def lixeira(ctx , *, lixo=None):  

    if lixo == "material radioativo" or lixo == "radioativo" or lixo == "radioatividade" or lixo == "uranio" or lixo == "plutonio" or lixo == "césio" or lixo == "estrôncio" or lixo == "polônio" or lixo == "amerício" or lixo == "tório" or lixo == "radônio":

        with open("images 2/lixeira_roxa.png", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)


    elif lixo == "metal" or lixo == "lata" or lixo == "aluminio" or lixo == "aço" or lixo == "ferro" or lixo == "cobre" or lixo == "chumbo" or lixo == "zinco" or lixo == "ouro" or lixo == "prata":

        with open("images 2/lixeira_amarela.jpg", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "papel" or lixo == "papelão" or lixo == "cartão" or lixo == "revista" or lixo == "jornal" or lixo == "livro" or lixo == "embalagem de papel" or lixo == "caixa de papelão" or lixo == "sacola de papel" or lixo == "papel de embrulho" or lixo == "papel higiênico" or lixo == "guardanapo" or lixo == "papel toalha":

        with open("images 2/lixeira_azul.jpg", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "algodão com sangue" or lixo == "algodão com secreção" or lixo == "algodão com pus" or lixo == "algodão com ferida" or lixo == "algodão com lesão" or lixo == "algodão com contaminação" or lixo == "algodão com infecção" or lixo == "algodão com bactéria" or lixo == "algodão com vírus" or lixo == "algodão com microrganismo" or lixo == "seringa com sangue" or lixo == "seringa com secreção" or lixo == "seringa com pus" or lixo == "seringa com ferida" or lixo == "seringa com lesão" or lixo == "seringa com contaminação" or lixo == "seringa com infecção" or lixo == "seringa com bactéria" or lixo == "seringa com vírus" or lixo == "seringa com microrganismo" or lixo == "luvas com sangue" or lixo == "luvas com secreção" or lixo == "luvas com pus" or lixo == "luvas com ferida" or lixo == "luvas com lesão" or lixo == "luvas com contaminação" or lixo == "luvas com infecção" or lixo == "luvas com bactéria" or lixo == "luvas com vírus" or lixo =="luvas com microrganismo" or lixo == "máscara com sangue" or lixo == "máscara com secreção" or lixo == "máscara com pus" or lixo == "máscara com ferida" or lixo == "máscara com lesão" or lixo == "máscara com contaminação" or lixo == "máscara com infecção" or lixo == "máscara com bactéria" or lixo == "máscara com vírus" or lixo == "máscara com microrganismo" or lixo ==  "compressa com sangue" or lixo == "compressa com secreção" or lixo =="compressa com pus" or lixo == "compressa com ferida" or  lixo == "compressa com lesão" or lixo == "compressa com contaminação" or  lixo == "compressa com infecção" or lixo == "compressa com bactéria" or lixo == "compressa com vírus" or lixo ==  "compressa com microrganismo" or lixo == "agulha com sangue" or lixo == "agulha com secreção" or lixo ==  "agulha com pus" or lixo == "agulha com ferida" or lixo == "agulha com lesão" or lixo == "agulha com contaminação" or lixo == "agulha com infecção" or lixo ==  "agulha com bactéria" or lixo == "agulha com vírus" or lixo == "agulha com microrganismo" or lixo == "tubo de coleta com sangue" or lixo == "tubo de coleta com secreção" or lixo == "tubo de coleta com pus" or lixo == "tubo de coleta com ferida" or lixo == "tubo de coleta com lesão" or lixo == "tubo de coleta com contaminação" or lixo == "tubo de coleta com infecção" or lixo == "tubo de coleta com bactéria" or lixo == "tubo de coleta com vírus" or lixo == "tubo de coleta com microrganismo" or lixo == "gaze com sangue" or lixo == "gaze com secreção" or lixo == "gaze com pus" or lixo == "gaze com ferida" or lixo == "gaze com lesão" or lixo == "gaze com contaminação" or lixo == "gaze com infecção" or lixo == "gaze com bactéria" or lixo == "gaze com vírus" or lixo == "gaze com microrganismo" or lixo == "fralda descartável com sangue" or lixo == "fralda descartável com secreção" or lixo == "fralda descartável com pus" or lixo == "fralda descartável com ferida" or lixo == "fralda descartável com lesão" or lixo == "fralda descartável com contaminação" or lixo == "fralda descartável com infecção" or lixo == "fralda descartável com bactéria" or lixo == "fralda descartável com vírus" or lixo == "fralda descartável com microrganismo" or lixo == "luva cirúrgica com sangue" or lixo == "luva cirúrgica com secreção" or lixo == "luva cirúrgica com pus" or lixo == "luva cirúrgica com ferida" or lixo == "luva cirúrgica com lesão" or lixo == "luva cirúrgica com contaminação" or lixo == "luva cirúrgica com infecção" or lixo == "luva cirúrgica com bactéria" or lixo == "luva cirúrgica com vírus" or lixo == "luva cirúrgica com microrganismo" or lixo == "curativo com sangue" or lixo == "curativo com secreção" or lixo == "curativo com pus" or lixo == "curativo com ferida" or lixo == "curativo com lesão" or lixo == "curativo com contaminação" or lixo == "curativo com infecção" or lixo == "curativo com bactéria" or lixo == "curativo com vírus" or lixo == "curativo com microrganismo" or lixo == "item hospitalar com sangue" or lixo == "item hospitalar com secreção" or lixo == "item hospitalar com pus" or lixo == "item hospitalar com ferida" or lixo == "item hospitalar com lesão" or lixo == "item hospitalar com contaminação" or lixo == "item hospitalar com infecção" or lixo == "item hospitalar com bactéria" or lixo == "item hospitalar com vírus" or lixo == "item hospitalar com microrganismo" or lixo == "item com sangue" or lixo == "item com secreção" or lixo == "item com pus" or lixo == "item com ferida" or lixo == "item com lesão" or lixo == "item com contaminação" or lixo == "item com infecção" or lixo == "item com bactéria" or lixo == "item com vírus" or lixo == "item com microrganismo": 
        with open("images 2/lixeira_branca.png", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "guardanapo sujo" or lixo == "fralda suja" or lixo == "papel higiênico sujo" or lixo == "absorvente sujo" or lixo == "absorvente usado" or lixo == "guardanapo usado" or lixo == "fralda usada" or lixo == "papel higiênico usado" or lixo == "bitucas de cigarro" or lixo == "adesivo" or lixo == "esponja" or lixo == "pano de chão" or lixo == "pano de limpeza" or lixo == "pano sujo" or lixo == "pano usado" or lixo == "isopor sujo":
        with open("images 2/lixeira_cinza.png", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "material orgânico" or lixo == "restos de comida" or lixo == "restos de alimento" or lixo == "restos de refeição" or lixo == "restos de frutas" or lixo == "restos de verduras" or lixo == "restos de legumes" or lixo == "restos de carne" or lixo == "restos de peixe" or lixo == "restos de frango" or lixo == "restos de ovo" or lixo == "restos de pão" or lixo == "restos de bolo" or lixo == "restos de biscoito" or lixo == "restos de doce" or lixo == "restos de chocolate" or lixo == "restos de leite" or lixo == "restos de queijo" or lixo == "restos de iogurte" or lixo == "restos de manteiga" or lixo == "restos de margarina" or lixo == "restos de gordura" or lixo == "restos de azeite" or lixo == "restos de vinagre" or lixo == "restos de tempero" or lixo == "restos de sal" or lixo == "restos de açúcar" or lixo == "restos de café" or lixo == "restos de chá" or lixo == "restos de suco" or lixo == "restos de refrigerante" or lixo == "restos de água" or lixo == "restos de bebida alcoólica" or lixo == "restos de bebida não alcoólica" or lixo == "restos de bebida quente" or lixo == "restos de bebida fria" or lixo == "restos de bebida gelada" or lixo == "restos de bebida morna" or lixo == "restos de bebida natural" or lixo == "restos de bebida artificial" or lixo == "restos de bebida industrializada" or lixo == "restos de bebida caseira" or lixo == "restos de bebida artesanal" or lixo == "restos de bebida fermentada" or lixo == "restos de bebida destilada" or lixo == "restos de bebida carbonatada" or lixo == "restos de bebida gaseificada" or lixo == "restos de bebida isotônica" or lixo == "restos de bebida energética" or lixo == "restos de bebida láctea" or lixo == "restos de bebida vegetal" or lixo == "restos de bebida alcoólica destilada" or lixo == "restos de bebida alcoólica fermentada":

        with open("images 2/lixeira_marrom.png", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "pilha de bateria" or lixo == "bateria" or lixo == "pilha" or lixo == "bateria de celular" or lixo == "bateria de notebook" or lixo == "bateria de carro" or lixo == "bateria de moto" or lixo == "bateria de controle remoto" or lixo == "bateria de brinquedo" or lixo == "bateria de relógio" or lixo == "bateria de câmera fotográfica" or lixo == "bateria de filmadora" or lixo == "bateria de lanterna" or lixo == "bateria de brinquedo eletrônico" or lixo == "eletrônicos pequenos" or lixo == "eletrônicos portáteis" or lixo == "pilhas de relógio" or lixo == "pilhas de brinquedo" or lixo == "pilhas de câmera fotográfica" or lixo == "pilhas de filmadora" or lixo == "pilhas de lanterna" or lixo == "pilhas de brinquedo eletrônico":

        with open("images 2/lixeira_laranja.jpg", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "madeira" or lixo == "serragem" or lixo == "pedaço de madeira" or lixo == "movel de madeira" or lixo == "caixote de madeira" or lixo == "caixa de madeira" or lixo == "pallet de madeira" or lixo == "tábua de madeira" or lixo == "prancha de madeira" or lixo == "painel de madeira" or lixo == "porta de madeira" or lixo == "janela de madeira" or lixo == "cerca de madeira" or lixo == "grade de madeira" or lixo == "escada de madeira" or lixo == "móvel antigo de madeira":

        with open("images 2/lixeira_preta.png", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "vidro" or lixo == "garrafa de vidro" or lixo == "pote de vidro" or lixo == "copo de vidro" or lixo == "taça de vidro" or lixo == "jarra de vidro" or lixo == "vidro quebrado" or lixo == "luminária quebrada" or lixo == "ampola quebrada" or lixo == "frascos de vidro quebrados" :

        with open("images 2/lixeira_verde.jpg", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo == "plástico" or lixo == "plastico" or lixo == "garrafa pet" or lixo == "saco plástico" or lixo == "sacola plástica" or lixo == "embalagem plástica" or lixo == "tampa plástica" or lixo == "canudo plástico" or lixo == "copinho plástico" or lixo == "pote plástico" or lixo == "tupperware" or lixo == "recipiente plástico" or lixo == "frasco plástico" or lixo == "tubo plástico" or lixo == "tampa de garrafa plástica" or lixo == "tampa de pote plástica" or lixo == "tampa de tupperware" or lixo == "tampa de recipiente plástica" or lixo == "tampa de frasco plástica" or lixo == "tampa de tubo plástica" or lixo == "tampa de garrafa pet" or lixo == "tampa de pote pet" or lixo == "tampa de tupperware pet" or lixo == "tampa de recipiente pet" or lixo == "tampa de frasco pet" or lixo == "tampa de tubo pet":

        with open("images 2/lixeira_vermelho.jpg", 'rb') as f:
            picture = discord.File(f)
        await ctx.send(file=picture)

    elif lixo is None:
        await ctx.send("Usa assim: `$lixeira pilha` ou `$lixeira seringa com sangue`")
        return

    else:
        await ctx.send("Lixo não reconhecido.")

    lixo = lixo.lower().strip()

@bot.command()
async def check(ctx):
    if ctx.message.attachments:

        for attachment in ctx.message.attachments:
            file_name = attachment.filename
            file_url = attachment.url
            await attachment.save(f"images/{attachment.filename}")
            await ctx.send(get_class(model_path = "./keras_model.h5", labels_path = "labels.txt", image_path = f"./images/{attachment.filename}"))
    else:
        await ctx.send("Nenhum arquivo anexado.")

bot.run("COLOQUE SEU TOKEN AQUI")
