from decifra import *

while True:

    print("""
╔════════════════════════════════════╗
║          🎮 DECIFRA PY 🎮          ║
╠════════════════════════════════════╣
║                                    ║
║  Escolha uma opção para continuar: ║
║                                    ║
║      [1] Novo Jogo                 ║
║      [2] Sair                      ║
║                                    ║
╚════════════════════════════════════╝
""")
    try:
        escolha = int(input('Qual a sua escolha? '))

    except:
        print('Operação invalida!')
        continue

    if escolha == 1:
        novo_jogo()

    elif escolha == 2:
        print('Saindo...')
        break