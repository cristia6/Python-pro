# Python-pro
# 🤖 Bot Discord - Classificador de Imagens

Bot do Discord que usa Inteligência Artificial para classificar imagens enviadas pelos usuários.

O projeto foi feito com Python, discord.py e um modelo treinado no Google Teachable Machine.

![Exemplo do bot funcionando](exemplo.png)

## Como funciona?

1. O usuário envia uma foto no Discord (ex: uma foto de um pombo)
2. O bot baixa a imagem
3. O modelo `keras_model.h5` analisa a imagem
4. O bot responde com a classe e a confiança, ex: `Pombo - 99%`

## Tecnologias usadas

- Python
- discord.py
- TensorFlow / Keras
- Google Teachable Machine

## Como rodar o projeto

1. Clone o repositório:
```bash
git clone https://github.com/cristia6/Python-pro.git

2. Instale as dependências:
pip install discord.py tensorflow pillow numpy

3. Crie um bot no Discord Developer Portal e coloque o token no arquivo bot2.py:
bot.run("SEU_TOKEN_AQUI")

4. Rode o bot:
python bot2.py

## Exemplo de uso

Envie uma foto no Discord e o bot responde:
> Pombo - 99% de confiança

## Estrutura do projeto

- bot2.py - Código principal do bot
- bot.py - Outra versão do bot
- bot_logic.py - Lógica extra do bot
- model.py - Função que carrega o modelo e classifica a imagem
- keras_model.h5 - Modelo treinado no Teachable Machine
- labels.txt - Classes do modelo
- Pipfile - Dependências do projeto

## Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.







