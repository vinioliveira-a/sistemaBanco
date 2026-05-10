
filaNormal = list()
filaPrioritaria = list()
senha = 1
adicionarClient = dict()

while True:
    print("\n--- Fila do Banco ---")
    print("1 - Gerar Senha")
    print("2 - Mostrar fila de senhas")
    print("3 - Chamar próxima senha")
    print("4 - Sair")

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:
        adicionarClient['nome'] = str(input("Nome: "))
        adicionarClient['idade'] = int(input("Idade: "))
        
        if adicionarClient['idade'] >= 60:
            senhaPref = f"{senha}PREF"
            filaPrioritaria.append(senhaPref)
            print(f"Nome: {adicionarClient['nome']}, Senha: {senhaPref}")

            senha += 1

        else:
            senhaNorm = senha
            filaNormal.append(senhaNorm)
            print(f"Nome: {adicionarClient['nome']}, Senha: {senhaNorm}")
            senha += 1
    
    elif opcao == 2:
        print("\n--- Fila Prioritária ---")
        for s in filaPrioritaria:
            print(s)

        print("\n--- Fila Normal ---")
        for s in filaNormal:
            print(s)

    elif opcao == 3:
        if filaPrioritaria:
            chamado = filaPrioritaria.pop(0)
            print(f"Próxima Senha: {chamado}")

        elif filaNormal:
            chamado = filaNormal.pop(0)
            print(f"Próxima Senha: {chamado}")
        
        else:
            print("Não possui mais senhas.")

    elif opcao == 4:
        print("Encerrando sistema.")
        break
    
    else:
        print("Opção inválida! Digite um número entre 1 e 4.")