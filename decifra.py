def novo_jogo():

    palavra = "teste"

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
            print('Essa palavara tem 5 letras!')
            tentativa += 1
            
        else:
            print('Palavra invalida!')
            continue

        for i in range(5):

            letra_correta = palavra[i]
            letra_usuario = escolha[i]

            if letra_usuario == letra_correta:
                print(f"A letra na posição {i + 1} está correta!")

            elif letra_usuario in palavra:
                print("Letra certa na posição errada!")

            else:
                print("Essa letra não existe na palavra!")


        if escolha == palavra:
            print("Parabéns! Você ganhou o jogo!")
            break