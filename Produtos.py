from dataclasses import dataclass, asdict
import json

def separador():
    print(f'\n{50*'-'}\n')
    
@dataclass
class RegistroProduto:
    IDProduto: int = 0
    NomeProduto: str = ''
    CategoriaProduto: str = ''
    ValorProduto: float = 0
    EstoqueAtual: int = 0
    EstoqueMinimo: int = 0

def registrarProduto(lista):
    registro = RegistroProduto()
    
    id = encontrarIDProduto(lista)
    registro.IDProduto = id

    while True:
        nome = input('Digite o nome do produto:  ').strip()
        if nome:
            registro.NomeProduto = nome
            break
        
        else:
            print('Este campo não pode ficar vazio!')

    while True:
        categoria = input('Digite a categoria do produto: ').strip()
        if categoria:
            registro.CategoriaProduto = categoria
            break
        
        else:
            print('Este campo não pode ficar vazio!')

    while True:
        valor = input('Digite o valor do produto: ').strip()
        valor = valor.replace(',', '.')
        
        if valor and valor[0] != '.' and valor[-1] != '.' and valor.count('.') <= 1 and valor.replace('.', '').isdigit():
            valor = float(valor)
            if valor > 0:
                registro.ValorProduto = valor
                break

            else:
                print('O valor não pode ser negativo.')

        elif valor.strip() == '':
            print('Este campo não pode ficar vazio!')
            print(50*'-')

        elif valor[0] == '.' or valor[-1] == '.':
            print('O valor não pode começar ou terminar com "." ou ","!')

        else:
            print('Digite apenas números!')

    while True:
        estoque = input('Digite o estoque do produto: ').strip()
        if estoque.isdigit():
            estoque = int(estoque)
            if estoque >= 0:
                registro.EstoqueAtual = estoque
                break
            
            else:
                print('Este campo não pode ser negativo!')

        elif estoque.strip() == '':
            print('Este campo não pode ficar vazio!')

        else:
            print('Digite apenas números!')

    while True:
        estoqueMinimo = input('Digite o estoque minímo desse produto: ')
        if estoqueMinimo.isdigit():
            estoqueMinimo = int(estoqueMinimo)
            if estoqueMinimo >= 0:
                registro.EstoqueMinimo = estoqueMinimo
                break

            else:
                print('Este campo não pode ser negativo!') 
        
        elif estoqueMinimo.strip() == '':
            print('Este campo não pode ficar vazio!')

        else:
            print('Digite apenas números!')
    
    separador()

    print(
        f'Produto cadastrado com sucesso!\n'
        f'\nProduto: {registro.NomeProduto}'
        f'\nID: {registro.IDProduto}'
        f'\nCategoria: {registro.CategoriaProduto}'
        f'\nValor: R${registro.ValorProduto}'
        f'\nEstoque: {registro.EstoqueAtual}'
        f'\nEstoque Minímo: {registro.EstoqueMinimo}'
    )

    return registro

def listarProdutos(lista):
    if len(lista) == 0:
        print('Sem produtos cadastrados!')

    else:
        for i in range(len(lista)):
            print(
                f'Produto {i+1}.\n Produto: {lista[i].NomeProduto}'
                f'\n ID: {lista[i].IDProduto:03d}'
                f'\n Categoria: {lista[i].CategoriaProduto}'
                f'\n Valor: R${lista[i].ValorProduto}'
                f'\n Estoque: {lista[i].EstoqueAtual}'
                f'\n Estoque minímo: {lista[i].EstoqueMinimo}\n'
            )

def contarProdutos(lista):
    print(len(lista), 'Produtos cadastrados.')

def carregarProdutos(lista):
    try:
        with open(lista, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
            return [RegistroProduto(**p) for p in dados]
    
    except FileNotFoundError:
        print('Arquivo produtos.json não encontrado! Iniciando com uma lista vazia.')
        return []

    except json.JSONDecodeError as erro:
        print(f'Erro ao interpretar o JSON: {erro}')
        separador()
        raise

def salvarProduto(lista, arquivo):
    with open(arquivo, 'w', encoding='utf-8') as file:
        json.dump([asdict(produto) for produto in lista], file, ensure_ascii=False, indent=4)

def encontrarIDProduto(lista):
    maiorID = 0
    for produto in lista:
        if produto.IDProduto > maiorID:
            maiorID = produto.IDProduto
    return maiorID + 1

def atualizarProduto(lista, arquivo):

    if len(lista) == 0:
        print('Sem produtos cadastrados.')
        return

    listarProdutos(lista)
    separador()
    while True:
        indice = input('Digite o número do produto que deseja atualizar: ')

        if indice.isdigit():
            indice = int(indice)
            indice -= 1

            if 0 <= indice < len(lista):
                produtoSelecionado = lista[indice]

                separador()

                while True:
                    print(
                        f'Produto: {produtoSelecionado.NomeProduto}'
                        f'\nCategoria: {produtoSelecionado.CategoriaProduto}'
                        f'\nValor: R${produtoSelecionado.ValorProduto}'
                        f'\nEstoque: {produtoSelecionado.EstoqueAtual}'
                        f'\nEstoque minímo: {produtoSelecionado.EstoqueMinimo}'
                        )

                    separador()

                    print('Digite oque deseja alterar.')
                    print('1- Nome.\n2- Categoria.\n3- Valor.\n4- Estoque.\n5- Estoque minímo.\n0- Voltar.')
                    opcao = input('Digite a opção: ')

                    separador()

                    if opcao == '1':
                        produtoSelecionado.NomeProduto = solicitarNome()
                        salvarProduto(lista, arquivo)
                        print('Nome do produto alterado com sucesso.')
                        return

                    elif opcao == '2':
                        produtoSelecionado.CategoriaProduto = solicitarCategoria()
                        salvarProduto(lista, arquivo)
                        print('Categoria do produto alterada com sucesso.')
                        return
                    
                    elif opcao == '3':
                        produtoSelecionado.ValorProduto = solicitarValor()
                        salvarProduto(lista, arquivo)
                        print('Valor alterado com sucesso.')
                        return
                    
                    elif opcao == '4':
                        produtoSelecionado.EstoqueProduto = solicitarEstoque()
                        salvarProduto(lista, arquivo)
                        print('Estoque do produto alterado com sucesso.')
                        return
                    
                    elif opcao == '5':
                        produtoSelecionado.EstoqueMinimo = solicitarEstoqueMinimo()
                        salvarProduto(lista, arquivo)
                        print('Estoque minímo do produto alterado com sucesso.')
                        return

                    elif opcao == '0':
                        print('Voltando.')
                        return

                    elif opcao.strip() == '':
                        print('Este campo não pode ficar vazio.')

                    else:
                        print('Opção inválida. Digite uma opção válida.')
       
        elif indice.strip() == '':
            print('Este campo não ficar vazio.')

        else:
            print('Digite apenas números.')

def solicitarNome():
    while True:
        nome = input('Digite o nome do produto:  ').strip()
        if nome:
            return nome
        print('Este campo não pode ficar vazio.')

def solicitarCategoria():
     while True:
        categoria = input('Digite a categoria do produto: ').strip()
        if categoria:
            return categoria
        print('Este campo não pode ficar vazio.')
            
def solicitarValor():
    while True:
        valor = input('Digite o valor do produto: ').strip()
        valor = valor.replace(',', '.')
        
        if valor and valor[0] != '.' and valor[-1] != '.' and valor.count('.') <= 1 and valor.replace('.', '').isdigit():
            valor = float(valor)
            if valor > 0:
                return valor

            else:
                print('O valor deve ser maior que zero.')

        elif valor.strip() == '':
            print('Este campo não pode ficar vazio!')
            print(50*'-')

        elif valor[0] == '.' or valor[-1] == '.':
            print('O valor não pode começar ou terminar com "." ou ","!')

        else:
            print('Digite apenas números!')

def solicitarEstoque():
    while True:
        estoque = input('Digite o estoque do produto: ').strip()
        if estoque.isdigit():
            estoque = int(estoque)
            if estoque >= 0:
                return estoque
            
            else:
                print('Este campo não pode ser negativo!')

        elif estoque.strip() == '':
            print('Este campo não pode ficar vazio!')

        else:
            print('Digite apenas números!')

def solicitarEstoqueMinimo():
    while True:
        estoqueMinimo = input('Digite o estoque minímo desse produto: ')
        if estoqueMinimo.isdigit():
            estoqueMinimo = int(estoqueMinimo)
            if estoqueMinimo >= 0:
                return estoqueMinimo

            else:
                print('Este campo não pode ser negativo!') 
        
        elif estoqueMinimo.strip() == '':
            print('Este campo não pode ficar vazio!')

        else:
            print('Digite apenas números!')