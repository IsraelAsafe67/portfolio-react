Compras = []

while True :
    print("Selecione uma opçao abaixo:\n"
          "1 - adicionar um item a lista\n"
          "2 - remover um item da lista\n"
          "3 - limpar a lista\n"
          "4 - mostrar a lista\n"
          "5 - sair")
    opçao = int(input("Digite a opçao desejada: "))
               
    if opçao == 1:
        produto = str(input("Digite o produto para ser adicionado a lista de cpmpras "))
        Compras.append(produto)
        print("Produto adicionado a lista!")
    elif opçao == 2:
        print("opção 2")
    elif opçao == 3:
        print("opção 3")
    elif opçao == 4:
        print(Compras)
    elif opçao == 5:
        print("OBRIGADO POR UTILIZAR O PROGRAMA!")
        break
    else:
        print("Digite uma opção válida")