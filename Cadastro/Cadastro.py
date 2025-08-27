# Projeto: Cadastro de clientes de banco (Avançado)
# Objetivo: Permitir cadastrar vários clientes em uma lista, sem duplicar CPF

# Criar uma lista vazia para armazenar os clientes
clientes = []

# Início do sistema
print("=== Sistema de Cadastro de Banco ===")

# Loop para permitir múltiplos cadastros
while True:
    print("\n--- Novo Cadastro ---")

    # Coletar dados do cliente
    nome = input("Digite o nome do cliente: ")
    idade = input("Digite a idade do cliente: ")
    cpf = input("Digite o CPF do cliente: ")

    # Verificação: não permitir cadastrar o mesmo CPF
    cpf_existente = False  # inicializa como falso

    for c in clientes:  # percorre todos os clientes já cadastrados
        if c["cpf"] == cpf:  # se CPF já existe
            cpf_existente = True
            break  # sai do loop, já encontramos duplicado

    if cpf_existente:
        print("X Erro: CPF já cadastrado. Tente novamente.")
        continue  # volta para o início do loop sem cadastrar

    # Criar um dicionário com os dados do cliente
    cliente = {
        "nome": nome,
        "idade": idade,
        "cpf": cpf
    }

    # Adicionar o cliente na lista
    clientes.append(cliente)
    print("✔ Cadastro realizado com sucesso!")

    # Pergunta se deseja cadastrar outro cliente
    continuar = input("Deseja cadastrar outro cliente? (S/N): ")
    if continuar.lower() != "s":  # se não for "s", encerra o loop
        break

# Exibe todos os clientes cadastrados
print("\n=== Lista de Clientes Cadastrados ===")
for cliente in clientes:
    print(f"Nome: {cliente['nome']} | Idade: {cliente['idade']} | CPF: {cliente['cpf']}")
