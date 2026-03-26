# #Apresentaçao do banco
# print("Bem vindo ao ProzBank")
# def cadastro():
# nome=(input("Digite seu nome: ")),
# cpf=int(input("Digite seu cpf: ")),
# email=(input("Digite seu email: ")),

# print("Verifique se os dados estão corretos.")
# print()

print("Bem-vindo ao ProzBank")

def realizar_cadastro():
    confirmado = False
    
    while not confirmado:
        # Coleta de dados
        nome = input("\nDigite seu nome: ")
        cpf = input("Digite seu CPF: ") # Dica: use string para CPF se não for calcular nada
        email = input("Digite seu email: ")

        # Exibição para conferência
        print("\n--- Verifique seus dados ---")
        print(f"Nome: {nome}")
        print(f"CPF: {cpf}")
        print(f"Email: {email}")

        # Pergunta de confirmação
        opcao = input("\nOs dados estão corretos? (S para Sim / N para Corrigir): ").upper()

        if opcao == 'S':
            print("Cadastro realizado com sucesso! Prosseguindo...")
            confirmado = True
            return {"nome": nome, "cpf": cpf, "email": email}
        else:
            print("Reiniciando o preenchimento...")

# Chamada da função
usuario = realizar_cadastro()

# Exemplo de como o programa segue após o "Sim"
print(f"\nBem-vindo ao sistema, {usuario['nome']}!")
