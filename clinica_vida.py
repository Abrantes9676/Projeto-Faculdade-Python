import statistics

pacientes = []




def cadastrar_paciente():
    
    print("\n--- CADASTRO ---")
    nome = input("Nome do paciente: ").strip()
    
    
    while True:
        try:
            idade = int(input("Idade: "))
            if idade < 0:
                raise ValueError
            break
        except ValueError:
            print("Entrada inválida. Digite a idade como um número positivo.")
            
    telefone = input("Telefone: ").strip()
    
    paciente = {"nome": nome, "idade": idade, "telefone": telefone}
    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!")

def ver_estatisticas():
    
    if not pacientes:
        print("\nNão há pacientes cadastrados para gerar estatísticas.")
        return

    
    total_pacientes = len(pacientes)
    
    
    idades = [p["idade"] for p in pacientes]
    
    
    idade_media = statistics.mean(idades)
    
    
    paciente_mais_velho = max(pacientes, key=lambda p: p["idade"])
    paciente_mais_novo = min(pacientes, key=lambda p: p["idade"])

    print("\n--- ESTATÍSTICAS DA CLÍNICA VIDA+ ---")
    print(f"Número total de pacientes: {total_pacientes}")
    print(f"Idade média dos pacientes: {idade_media:.1f} anos")
    print(f"Paciente mais velho: {paciente_mais_velho['nome']} ({paciente_mais_velho['idade']} anos)")
    print(f"Paciente mais novo: {paciente_mais_novo['nome']} ({paciente_mais_novo['idade']} anos)")

def buscar_paciente():
    
    if not pacientes:
        print("\nNão há pacientes cadastrados para buscar.")
        return

    nome_busca = input("\nDigite o nome do paciente para buscar: ").strip().lower()
    encontrados = [p for p in pacientes if nome_busca in p["nome"].lower()]
    
    if encontrados:
        print(f"\n--- PACIENTES ENCONTRADOS ({len(encontrados)}) ---")
        for p in encontrados:
            print(f"Nome: {p['nome']}, Idade: {p['idade']}, Telefone: {p['telefone']}")
    else:
        print(f"Nenhum paciente encontrado com o nome '{nome_busca}'.")

def listar_pacientes():
    
    if not pacientes:
        print("\nNão há pacientes cadastrados.")
        return

    print("\n--- LISTA DE TODOS OS PACIENTES ---")
    for i, p in enumerate(pacientes):
        print(f"ID {i+1}: Nome: {p['nome']}, Idade: {p['idade']}, Telefone: {p['telefone']}")

def menu_principal():
    while True:
        print("\n=== SISTEMA CLÍNICA VIDA+ ===")
        print("1. Cadastrar_paciente")
        print("2. Ver_estatísticas")
        print("3. Buscar_paciente")
        print("4. Listar_todos_os_pacientes")
        print("5. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == '1':
            cadastrar_paciente()
        elif escolha == '2':
            ver_estatisticas()
        elif escolha == '3':
            buscar_paciente()
        elif escolha == '4':
            listar_pacientes()
        elif escolha == '5':
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


# ... todo o seu código acima ...

menu_principal()



