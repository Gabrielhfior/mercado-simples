import os, time

dinheiro = 100
carrinho = []

def limpa():
    os.system('cls' if os.name == 'nt' else 'clear')
    
while True:
    limpa()
    
    print("Bem vindo ao Supermercado Beira Mar!")
    print("1 - Comprar maçã (R$5)")
    print("2 - Comprar pão (R$8)")
    print("3 - Comprar leite (R$10)")
    print("4 - Ver carrinho")
    print("5 - Ver saldo")
    print("6 - Sair")
    opcao = int(input("O que você deseja fazer?: "))  

    if opcao == 1: #comprar maçã
        if dinheiro >= 5:
            limpa()
            dinheiro -= 5
            print("Você comprou uma Maçã!")
            carrinho.append("Maçã")
            time.sleep(1)
            limpa()
        else:
            limpa()
            print("Saldo insuficiente!")
            time.sleep(1)
            limpa()
    elif opcao == 2: #comprar pão
        if dinheiro >= 8:
            limpa()
            dinheiro -= 8
            print("Você comprou um Pão!")
            carrinho.append("Pão")
            time.sleep(1)
            limpa()
    elif opcao == 3: #comprar leite
        if dinheiro >= 10:
            limpa()
            dinheiro -= 10
            print("Você comprou um Leite!")
            carrinho.append("Leite")
            time.sleep(1)
            limpa()
    elif opcao == 4: #mostrar carrinho
        limpa()
        print("Carrinho: ")
        for item in carrinho:
            print("-", item)
            time.sleep(0.05)
        
        voltar = int(input("Pressione '1' para voltar: "))
        if voltar == 1:
            print("Retornando à tela inicial...")
            time.sleep(1)
            limpa()
    elif opcao == 5:
        limpa()
        print("=======")
        print("Saldo:")
        print(dinheiro)
        print("=======")
        
        voltar = int(input("Pressione '1' para voltar: "))
        if voltar == 1:
            print("Retornando à tela inicial...")
            time.sleep(1)
            limpa()
    elif opcao == 6:
        print("Fim do programa!")
        break