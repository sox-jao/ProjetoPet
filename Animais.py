from dataclasses import dataclass, asdict
import json
import Clientes

# Separador de linhas
def separador():
    print(f'\n{50*'-'}\n')
###########################################
# Registro de animais
@dataclass
class RegistroAnimais:
    IDAnimal: int = 0
    NomeAnimal: str = ''
    EspecieAnimal: str = ''
    IdadeAnimal: str = ''
    IDCliente: int = 0

###########################################
# Cadastro de animais
def cadastroAnimais(listaAnimais,listaCliente):

    if len(listaCliente) == 0: 
        print('Nenhum cliente cadastrado! Primeiro cadastre um cliente antes de registrar um animal')
        return

    registro = RegistroAnimais()
    registro.IDAnimal = encontrarIDAnimal(listaAnimais)
#escolher dono do animal
    print('Escolha o dono do animal: ')
    Clientes.listarClientes(listaCliente)
    separador()    
    while True:
        escolha = input('Digite o numero do cliente/dono do animal (ou 0 para voltar): ')
        if escolha == '0':
            print('Voltando!')
            return
        elif escolha.isdigit():
            i = int(escolha) - 1
            if 0 <= i < len(listaCliente):
                registro.IDCliente = listaCliente[i].IDCliente
                print(f'Dono selecionado: {listaCliente[i].NomeCliente}')
                separador()
                break
            else: 
                print('Cliente não encontrado! Digite um numero valido da lista. ')
        elif escolha == '':
            print('Este campo não deve ficar vazio!')
        else: 
            print('Digite apenas numeros!')

    while True:
        #cadastro nome do animal
        nome = input('Digite o nome do animal, ou "0" para retornar ao menu: ').strip().lower()

        if nome == '0':
            print('Voltando!')
            return
        elif nome:
            registro.NomeAnimal = nome
            break
        else:
            print('O nome não pode ficar vazio!')

    while True:
        #cadastro especie do animal
        especie = input('Digite a especie do Animal (Ex: Gato, Cachorro, etc): ').strip().lower()
        if especie:
            registro.EspecieAnimal = especie
            break
        else: 
            print('Digite uma especie!')

    while True: 
        #cadastro idade do animal
        idade = input('Digite a idade do animal: ').strip()
        if idade.isdigit():
            registro.IdadeAnimal = str(idade)
            break
        else: 
            print('Digite apenas numeros!')
    separador()
    print(f'Animal {registro.NomeAnimal} registrado com sucesso! ID:{registro.IDAnimal}')
    return registro

###########################################

def encontrarIDAnimal(lista):
    maiorID = 0
    for animal in lista:
        if animal.IDAnimal > maiorID:
            maiorID = animal.IDAnimal
    return maiorID + 1

        
###########################################
# Listar animais
def listarAnimais(listaAnimais, listaCliente):
    if len(listaAnimais) == 0:
        print('Sem animais cadastrados!')
    else:
        for i in range(len(listaAnimais)):
            animal = listaAnimais[i]

            nomeDono = 'Dono não encontrado'
            if listaCliente is not None:
                for cliente in listaCliente:
                    if cliente.IDCliente == animal.IDCliente:
                        nomeDono = cliente.NomeCliente
                        break


            print(
                f'Animal {i + 1}. \n Nome: {listaAnimais[i].NomeAnimal}'
                f'\n Especie: {listaAnimais[i].EspecieAnimal}'
                f'\n Idade: {listaAnimais[i].IdadeAnimal} anos\n'
            )

###########################################
# Contar animais
def contarAnimais(lista):
    print(f'Total de animais cadastrados: {len(lista)}')

###########################################
# Carregar e salvar animais
def carregarAnimais(lista):
    try:
        with open(lista, 'r', encoding = 'utf-8') as arquivo:
            dados = json.load(arquivo)
            return [RegistroAnimais(**p) for p in dados]
    
    except FileNotFoundError:
        print('Arquivo animais.json não encontrado! Iniciando com uma lista vazia.')
        return []
    
    except json.JSONDecodeError as erro:
        print(f'Erro ao interpretar o JSON: {erro}')
        separador()
        raise
                      
###########################################
# Carregar e salvar animais
def salvarAnimais(lista, arquivo):
    with open(arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump([asdict(animais) for animais in lista], arquivo, ensure_ascii=False, indent=4)

###########################################
# Deletar animal
def deletarAnimal(listaAnimais, listaCliente, arquivo):
    
    if len(listaAnimais) == 0:
        print('Sem animais cadastrados.')
        return
    listarAnimais(listaAnimais, listaCliente)
    separador()
    

    while True:
        indice = input('Digite o número do animal que deseja atualizar: ')
        if indice.isdigit():
            indice = int(indice)
            posicao = -1

            for i in range(len(listaAnimais)):
                if listaAnimais[i].IDAnimal == indice:
                    posicao = i
                    break

            if posicao != -1:
                animalSelecionado = listaAnimais[posicao]
                
                separador()
                while True:
                    print(f'Nome: {animalSelecionado.NomeAnimal}')
                    especie = animalSelecionado.EspecieAnimal
                    idade = animalSelecionado.IdadeAnimal
                    print(f'Especie: {especie}')
                    print(f'Idade: {idade} anos')
                    print(f'\n{25*'=-'}\n')
                    
                    print('###--Comfirme--###')
                    print('Deseja mesmo excluir esse Animal?')
                    print('1- SIM\n2- NÃO, escolher outro Animal\n0- Voltar')
                    opcao = input('Digite a opção: ')
                    if opcao == '1':
                        listaAnimais.pop(posicao)
                        salvarAnimais(listaAnimais, arquivo)
                        separador()
                        print(f'Animal {animalSelecionado.NomeAnimal} excluido com sucesso.')
                        return
                        
                    elif opcao == '2':
                        break
                        
                    elif opcao == '0':
                        print('Voltando.')
                        return

                    else:
                        print('Opção inválida. Digite um opção válida.')
            else:
                print('Opção inválida. Digite uma opção válida.')

        elif indice == '':
            print('Este campo não pode ficar vazio.')    
            print(50*'-')
        
        else:
            print('Digite apenas números.')
            print(50*'-')

###########################################

def atualizarAnimais(listaAnimais, listaCliente, arquivo):

    if len(listaAnimais) == 0:
        print('Sem animais cadastrados.')
        return

    listarAnimais(listaAnimais, listaCliente)
    while True:

        indice = input('Digite o número do animal que deseja atualizar: ')
        if indice.isdigit():
            indice = int(indice) 
            posicao = -1

            for i in range(len(listaAnimais)):
                if listaAnimais[i].IDAnimal == indice:
                    posicao = i
                    break

            if posicao != -1:
                animalSelecionado = listaAnimais[posicao]

                separador()

                while True:
                    print(f'Nome: {animalSelecionado.NomeAnimal}')
                    print(f'Especie: {animalSelecionado.EspecieAnimal}')
                    print(f'Idade: {animalSelecionado.IdadeAnimal} anos')
                    separador()

                    print('Digite oque deseja alterar.')
                    print(
                        '1- Nome.' 
                        '\n2- Idade.' 
                        '\n3- Troca de Dono' 
                        '\n0- Voltar'
                    )
                    opcao = input('Digite a opção: ').strip()
                    if opcao == '1':
                        animalSelecionado.NomeAnimal = solicitarNomeAnimal()
                        salvarAnimais(listaAnimais, arquivo)
                        print('Nome do animal atualizado com sucesso.')
                        separador()
                        return

                    elif opcao == '2':
                        animalSelecionado.IdadeAnimal = solicitarIdadeAnimal()
                        salvarAnimais(listaAnimais, arquivo)
                        print('Idade do animal atualizado com sucesso.')
                        separador()
                        return
                    elif opcao == '3':
                        if not listaCliente:
                            print('Nenhum cliente cadastrado para realização de troca!')
                            return
                        Clientes.listarClientes(listaCliente)
                        while True:
                            novoDono = input('Digite o id do novo dono: ').strip()
                            if novoDono.isdigit():
                                idNovo = int(novoDono) - 1
                                if 0 <= idNovo < len(listaCliente):
                                    animalSelecionado.IDCliente = listaCliente[idNovo].IDCliente
                                    salvarAnimais(listaCliente, arquivo)
                                    print('Dono do animal atualizado com sucesso!')
                                    return
                                else:
                                    print('Cliente não encontrado!')
                            else:
                                print('Digite apenas numeros!')

                    elif opcao == '0':
                        print('Voltando.')
                        return
                
                    else:
                        print('Opção inválida. Digite um opção válida.')

            else:
                print('Opção inválida. Digite uma opção válida.')

        elif indice.strip() == '':
            print('Este campo não pode ficar vazio.')
            print(50*'-')

        else:
            print('Digite apenas números.')
            print(50*'-') 
        
###########################################

def solicitarNomeAnimal():
    while True:
        nome = input('Nome do Animal: ').strip()
        if nome:
            return nome
        print('O nome não pode ficar vazio.')

###########################################

def solicitarIdadeAnimal():
    while True:
        idade = input('Idade do animal: ').strip()
        if idade.isdigit():
            return idade
        else:
            print('Digite apenas números.')
