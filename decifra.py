from menu import *

while True:

    def novo_jogo():

        palavra = 'teste'

        print("""
═══════════════════════════════════════
        ⚠️  DESAFIO INICIADO! ⚠️

Você possui 5 tentativas para acertar
uma palavra que contém 5 letras.

             Boa sorte!
═══════════════════════════════════════
""")

        escolha = input('Qual a sua tentativa? ').lower()

        for i in range(5):
                letra_correta = palavra[i]
                letra_usuario = escolha[i]

                if letra_usuario == letra_correta:
                        print(f"A letra na posição {i + 1} está correta!")

                else:
                      print('A palavra esta errada!')