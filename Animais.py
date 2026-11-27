from dataclasses import dataclass
import random
import re 

# Separador de linhas
def separador():
    print(f'\n{50*'-'}\n')
###########################################
# Registro de animais
@dataclass
class RegistroAnimais:
    NomeAnimal: str = ''
    EspecieAnimal: str = ''
    IdadeAnimal: str = ''
    IndiceAnimal: int = 0

###########################################
# Cadastro de animais
def cadastroAnimais(lista):
    registro = RegistroAnimais()
    # registro.IndiceAnimal = gerarIdAnimal(lista)  # Atribui o ID gerado
    while True:
        #cadastro nome do animal
        nome = input('Digite o nome do animal, ou "Voltar" para retornar ao menu: ').strip().lower()

        if nome =='voltar':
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
    print('Animal registrado com sucesso!')
    salvarAnimais()
    return registro

###########################################

# def gerarIdAnimal(lista):

        
###########################################
# Listar animais
def listarAnimais(lista):
    if len(lista) == 0:
        print('Sem animais cadastrados!')
    else:
        for i in range(len(lista)):
            print(f'Animal {i + 1}. Nome: {lista[i].NomeAnimal}')
            print(f'Especie: {lista[i].EspecieAnimal}')
            print(f'Idade: {lista[i].IdadeAnimal} anos')

###########################################
# Contar animais
def contarAnimais(lista):
    print(len(lista))
    print('Total de animais cadastrados!')

###########################################
# Carregar e salvar animais
def carregarAnimais():
    animais = []
    arquivo = open('Dados/animais.txt', 'a')
    arquivo.close()

    arquivo = open('Dados/animais.txt', 'r')

    for linha in arquivo:
        if linha.strip():
            dados = linha.strip().split(';')
            registro = RegistroAnimais(int(dados[0],dados[1], dados[2]))
            animais.append(registro)
    arquivo.close()
    return animais

###########################################
# Carregar e salvar animais
def salvarAnimais(lista):
    arquivo = open('Dados/animais.txt', 'w')

    for animal in lista:
        arquivo.write(f'{animal.NomeAnimal};{animal.EspecieAnimal};{animal.IdadeAnimal}\n')
    arquivo.close()

###########################################
# Deletar animal
def deletarAnimal(lista):
    
    if len(lista) == 0:
        print('Sem animais cadastrados.')
        return
    listarAnimais(lista)

    while True:
        indice = input('Digite o codigo(Id) do Animal que deseja excluir: ')
        if indice.isdigit():
            indice = int(indice)
            posicao = -1

            for i in range(len(lista)):
                if lista[i].IndiceAnimal == indice:
                    posicao = i

            if posicao != -1:
                
                animalSelecionado = lista[posicao]
                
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
                        lista.pop(posicao)
                        salvarAnimais(lista)
                        print(f'Animal {animalSelecionado.NomeAnimal} excluido com sucesso.')
                        return
                        
                    elif opcao == '2':
                        break
                        
                    elif opcao == '0':
                        print('Voltando.')
                        return

                    else:
                        print('Opção inválida. Digite um Animal válido.')
            else:
                print('ID invalido. Digite um ID válido.')

        elif indice.strip() == '':
            print('Este campo não pode ficar vazio.')    
            print(50*'-')
        
        else:
            print('Digite apenas números.')
            print(50*'-')
        salvarAnimais()

###########################################

def atualizarAnimais(lista):

    if len(lista) == 0:
        print('Sem animais cadastrados.')
        return

    listarAnimais(lista)
    while True:

        indice = input('Digite o código (Id) do animal que deseja atualizar: ')
        if indice.isdigit():
            indice = int(indice) 
            posicao = -1

            for i in range(len(lista)):
                if lista[i].IndiceAnimal == indice:
                    posicao = i

            if posicao != -1:
                animalSelecionado = lista[posicao]

                separador()

                while True:
                    print(f'Nome: {animalSelecionado.NomeAnimal}')
                    especie = animalSelecionado.EspecieAnimal
                    idade = animalSelecionado.IdadeAnimal
                    print(f'Especie: {especie}')
                    print(f'Idade: {idade} anos')
                    print('Digite oque deseja alterar.')
                    print('1- Nome.\n2- Idade.\n0- Voltar')
                    opcao = input('Digite a opção: ')
                    if opcao == '1':
                        animalSelecionado.NomeAnimal = solicitarNomeAnimal()
                        salvarAnimais(lista)
                        print('Nome do animal atualizado com sucesso.')
                        separador()
                        return

                    elif opcao == '2':
                        animalSelecionado.IdadeAnimal = solicitarIdadeAnimal()
                        salvarAnimais(lista)
                        print('Idade do animal atualizado com sucesso.')
                        separador()
                        return

                    elif opcao == '0':
                        print('Voltando.')
                        return
                
                    else:
                        print('Opção inválida. Digite um Animal válido.')
                

            else:
                print('ID invalido. Digite um ID válido.')

        elif indice.strip() == '':
            print('Este campo não pode ficar vazio.')
            print(50*'-')

        else:
            print('Digite apenas números.')
            print(50*'-') 
        salvarAnimais() 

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
