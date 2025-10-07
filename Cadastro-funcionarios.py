#FUNCÕES

#Função de cadastro de usuário
def cadastrar_funcionario(id):
    nome = input('Insira seu nome: ')
    setor = input('Insira seu setor: ')
    salario = int(input('Insira seu salário: '))

    novo_funcionario = {
        'id': id,
        'nome': nome,
        'setor': setor,
        'salario': salario,}
    #Adiciona uma cópia do dicionário a lista de funcionários
    lista_funcionarios.append(novo_funcionario.copy())

#Função de consulta de funcionários
def consultar_funcionarios():
    while True:
        try:
            #Menu de dentro da função 2.1 2.2 ...
            print('\n--------MENU DE CONSULTA-----------')
            print('-----------------------------------')
            print('1. Consultar Todos')
            print('2. Consultar por Id')
            print('3. Consultar por Setor')
            print('4. Retornar ao menu')
            opcao = int(input('Qual a opção desejada? '))

            #Todos os funcionários
            if opcao == 1:
                if not lista_funcionarios:
                    print('Não há funcionários cadastrados')
                #Print de todos os funcionários de dentro da lista
                else:
                    print('\n--- Lista de todos os funcionários ---\n')
                    for funcionario in lista_funcionarios:
                        for chave, valor in funcionario.items():
                            print(f'{chave}: {valor}')
                        print('---')

            #Busca por ID
            elif opcao == 2:
                id = int(input('Insira seu ID: '))
                encontrado = False #Com intuito de identificar se foi encontrado o funcionário ou não
                for funcionario in lista_funcionarios:
                    for chave, valor in funcionario.items():
                        if funcionario['id'] == id:
                            print(f'{chave}: {valor}') #Print caso o funcionário seja encontrado
                            encontrado = True
                if not encontrado:
                    print('Funcionário inexistente!')

            #Busca por setor
            elif opcao == 3:
                setor = input('Insira o setor de busca: ')
                encontrado = False
                for funcionario in lista_funcionarios:
                    for chave, valor in funcionario.items():
                        if funcionario['setor'] == setor:
                            print(f'{chave}: {valor}')
                            encontrado = True
                if not encontrado:
                    print('Setor de busca inexistente!')

            #Opção de sair e voltar ao menu principal
            elif opcao == 4:
                print('Saindo...')
                return
            else:
                print('Digite uma opção válida!')

        except ValueError:
            print('De preferência, digite um número inteiro!')

#Função de remover funcionário
def remover_funcionario():
    while True:
        try:
            opcao = int(input('Insira o ID: '))
            encontrado = False

            #Pesquisa o funcionário por ID, caso ache, remove o mesmo
            for funcionario in lista_funcionarios:
                if funcionario['id'] == opcao:
                    lista_funcionarios.remove(funcionario)
                    encontrado = True
                    print(f'Funcionário de ID: {opcao} removido com sucesso!\n')
                    break

            if not encontrado:
                print('Usuário não encontrado!')

            break
        except ValueError:
            print('Entrada incorreta! Tente usar números!')


#MAIN CODE
print('Bem-vindos! Me chamo Kaique Chaves')

lista_funcionarios = []
id_global = 5424784

while True:
    try:
        #Menu principal
        print('\n-------SELECIONE UMA OPÇÃO-------')
        print('---------------------------------')
        print('1. Cadastrar funcionário')
        print('2. Consultar funcionário')
        print('3. Remover funcionário')
        print('4. Encerrar o programa')
        selecao = int(input('>>> '))
        if selecao == 1:
            cadastrar_funcionario(id_global)
            id_global += 1 #sempre adiciona +1 ao ID conforme for criando usuários
        elif selecao == 2:
            consultar_funcionarios()
        elif selecao == 3:
            remover_funcionario()
        elif selecao == 4:
            print('Encerrando o programa...')
            break
        else:
            print('Opção incorreta!')
    except ValueError:
        print('De preferência, digite um número inteiro!')
