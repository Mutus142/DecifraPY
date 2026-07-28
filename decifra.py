import random

def novo_jogo():

    lista_palavras = [
        "navio" , "livro" , "termo" , "jogos" , "teste" ,
        "letra" , "print" , "festa" , "porta" , "tigre"
    ]

    palavra = random.shuffle(lista_palavras)
    palavra = lista_palavras[0]

    print("""
═══════════════════════════════════════
        ⚠️  DESAFIO INICIADO! ⚠️

Você possui 5 tentativas para acertar
uma palavra que contém 5 letras.

             Boa sorte!
═══════════════════════════════════════
""")


    tentativa = 0
    max_tentativa = 5

    while tentativa < max_tentativa:
        tentativas_restantes = max_tentativa - tentativa
        print(f"Você ainda tem {tentativas_restantes} tentativas!")

        escolha = input("Qual a sua tentativa? ").lower()

        if len(escolha) == 5:
            tentativa += 1
            
        else:
            print('Palavra invalida!')
            continue

        if escolha == palavra:
            print("Parabéns! Você ganhou o jogo!")
            break

        for i in range(5):

            letra_correta = palavra[i]
            letra_usuario = escolha[i]

            if letra_usuario == letra_correta:
                print(f"A letra na posição {i + 1} está correta!")

            elif letra_usuario in palavra:
                print("Letra certa na posição errada!")

            else:
                print("Essa letra não existe na palavra!")
