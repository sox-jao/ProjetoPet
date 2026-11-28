from dataclasses import dataclass, asdict
import json

def separador():
    print(f"\n{50*'-'}\n")

@dataclass
class RegistroCliente:
    IDCliente: int = 0
    NomeCliente: str = ''
    TelefoneCliente: str = ''

def registrarCliente(lista):
    registro = RegistroCliente()
    while True: 
        nome = input('Nome do Cliente: ').strip()
        if nome:
            registro.NomeCliente = nome
            break
        else:
            print('O nome não pode ficar vazio!')

    while True:
        numero = input('Telefone do Cliente: ').strip().replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
        if numero.isdigit() and len(numero) == 11:
            registro.TelefoneCliente = numero
            break 
        else:
            print('Telefone inválido! Utilize apenas números e formato brasileira (XX) 9XXXX-XXXX.')
    
    id = encontrarIDCliente(lista)
    registro.IDCliente = id
    print(f'Cliente: {registro.NomeCliente} registrado com sucesso!\nID: {id}')
    
    return registro
    
def listarClientes(lista):
    if len(lista) == 0:
        print('Sem clientes cadastrados!')
    else:
        for i in range(len(lista)):
            Telefone = lista[i].TelefoneCliente 
            ddd = Telefone[:2]
            parte1 = Telefone[2:7]
            parte2 = Telefone[7:] 
            print(f'Cliente {i+1}.\n ID: {lista[i].IDCliente:03d}\n Nome: {lista[i].NomeCliente}')
            print(f' Telefone: ({ddd}) {parte1}-{parte2}\n')
        
def contarClientes(lista):
    print(len(lista), 'Clientes cadastrados.')

def carregarClientes(lista):
    try:
        with open(lista, 'r', encoding = 'utf-8') as arquivo:
            dados = json.load(arquivo)
            return [RegistroCliente(**p) for p in dados]

    except FileNotFoundError:
        print('Arquivo clientes.json não encontrado! Iniciando com uma lista vazia.')
        separador()
        return []

    except json.JSONDecodeError as erro:
        print(f'Erro ao interpretar o JSON: {erro}')
        separador()
        raise

def salvarClientes(lista, arquivo):
    with open(arquivo, 'w', encoding='utf-8') as file:
        json.dump([asdict(cliente) for cliente in lista], file, ensure_ascii=False, indent=4)
                  
def atualizarClientes(lista, arquivo):

    if len(lista) == 0:
        print('Sem clientes cadastrados.')
        return

    listarClientes(lista)
    separador()
    while True:

        indice = input('Digite o número do cliente quedeseja atualizar: ')
        if indice.isdigit():
            indice = int(indice) 
            indice -= 1

            if 0 <= indice < len(lista):
                clienteSelecionado = lista[indice]

                separador()

                while True:
                    print(f'Nome: {clienteSelecionado.NomeCliente}')
                    telefone = clienteSelecionado.TelefoneCliente
                    ddd = telefone[:2]
                    parte1 = telefone[2:7]
                    parte2 = telefone[7:]
                    print(f'Telefone: ({ddd}) {parte1}-{parte2}')
                    
                    separador()
                    
                    print('Digite oque deseja alterar.')
                    print('1- Nome.\n2- Telefone.\n0- Voltar')
                    opcao = input('Digite a opção: ')
                    
                    separador()
                    
                    if opcao == '1':
                        clienteSelecionado.NomeCliente = solicitarNome()
                        salvarClientes(lista, arquivo)
                        print('Nome do cliente alterado com sucesso.')
                        return

                    elif opcao == '2':
                        clienteSelecionado.TelefoneCliente = solicitarTelefone()
                        salvarClientes(lista, arquivo)
                        print('Telefone do cliente alterado com sucesso.')
                        return

                    elif opcao == '0':
                        print('Voltando.')
                        return

                    elif opcao.strip() == '':
                        print('Este campo não pode ficar vazio.')
                        
                    else:
                        print('Opção inválida. Digite uma opção válida.')
                

            else:
                print('Opção inválida. Digite um cliente válido.')

        elif indice.strip() == '':
            print('Este campo não pode ficar vazio.')
            print(50*'-')

        else:
            print('Digite apenas números.')
            print(50*'-')     

def solicitarNome():
    while True:
        nome = input('Nome do Cliente: ').strip()
        if nome:
            return nome
        print('O nome não pode ficar vazio.')

def solicitarTelefone():
    while True:
        telefone = input('Telefone do cliente: ').strip()
        telefone = telefone.replace(' ', '').replace('-', '').replace('(', '').replace(')', '')
        if telefone.isdigit() and len(telefone) == 11:
            return telefone
        print('Telefone inválida! Utilize apenas números e formato brasileira (XX) X XXXX-XXXX.')

def deletarCliente(lista, arquivo):

    if len(lista) == 0:
        print('Sem clientes cadastrados.')
        return
    listarClientes(lista)

    while True:
        indice = input('Digite o número do cliente que deseja excluir: ')
        if indice.isdigit():
            indice = int(indice)
            indice -= 1

            if 0 <= indice < len(lista):
                clienteSelecionado = lista[indice]
                
                separador()
                while True:
                    print(f'Nome: {clienteSelecionado.NomeCliente}')
                    telefone = clienteSelecionado.TelefoneCliente
                    ddd = telefone[:2]
                    parte1 = telefone[2:7]
                    parte2 = telefone[7:]
                    print(f'Telefone: ({ddd}) {parte1}-{parte2}')
                    print(f'\n{25*'=-'}\n')
                    
                    print('###--Confirme--###')
                    print('Deseja mesmo excluir esse cliente?')
                    print('1- SIM\n2- NÃO, escolher outro cliente\n0- Voltar')
                    opcao = input('Digite a opção: ')
                    if opcao == '1':
                        lista.pop(indice)
                        salvarClientes(lista, arquivo)
                        print(f'Cliente {clienteSelecionado.NomeCliente} excluído com sucesso.')
                        return
                        
                    elif opcao == '2':
                        break
                        
                    elif opcao == '0':
                        print('Voltando.')
                        return

                    else:
                        print('Opção inválida. Digite uma opção válida.')

            else:
                print('Cliente não encontrado!')
                print(50*'-')



        elif indice.strip() == '':
            print('Este campo não pode ficar vazio.')    
            print(50*'-')
        
        else:
            print('Digite apenas números.')
            print(50*'-')

def encontrarIDCliente(lista):
    maiorID = 0
    for cliente in lista:
        if cliente.IDCliente > maiorID:
            maiorID = cliente.IDCliente
    return maiorID + 1