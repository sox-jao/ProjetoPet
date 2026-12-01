import Clientes
import Animais
import Produtos
import Relatorios
import json

def separador():
    print(f"\n{50*'-'}\n")

try:
    clientes = Clientes.carregarClientes('Dados/clientes.json')

except json.JSONDecodeError:
    clientes = None
    print('AVISO: Arquivo de clientes vazio ou corrompido!')
    print('O gerenciamente de clientes ficará indisponível!')
    separador()

try:
    animais = Animais.carregarAnimais('Dados/animais.json')

except json.JSONDecodeError:
    animais = None
    print('AVISO: Arquivo de animais vazio ou corrompido!')
    print('O gerenciamento de animais ficará indisponível!')
    separador()

try:
    produtos = Produtos.carregarProdutos('Dados/produtos.json')

except json.JSONDecodeError:
    produtos = None
    print('AVISO: Arquivo de produtos vazio ou corrompido!')
    print('O gerenciamento de produtos ficará indisponível!')
    separador()

try:
    movimentacoes = Produtos.carregarMovimentacao('Dados/movimentacoes.json')

except json.JSONDecodeError:
    movimentacoes = None
    print('AVISO: Arquivo de movimentações vazio ou corrompido!')
    print('Registrar vendas e estoque ficará indisponível')
    separador()

while True:
    print('####----SISTEMA PETSHOP----####')
    print(
        '1- Gerenciar clientes.' 
        '\n2- Gerenciar animais.' 
        '\n3- Gerenciar produtos.' 
        '\n4- Relatórios'
        '\n0- Sair.'
    )
    
    separador()
    
    OpcaoMenuPrincipal = input('Digite a opção: ').strip()
    
    separador()

    if OpcaoMenuPrincipal == '1':
        if clientes is None:
            print('Não está disponível!\nVerifique o arquivo Dados/clientes.json!') 
            separador()   

        else:
            while True:
                print('####----Gerenciar Clientes----####')
                print(
                    '1- Cadastrar novo cliente.' 
                    '\n2- Listar clientes.' 
                    '\n3- Quantidade de clientes cadastrados.' 
                    '\n4- Alterar Cliente.' 
                    '\n5- Excluir cliente.'
                    '\n0- Voltar ao menu inicial.'
                )
                separador()
                
                OpcaoMenuCliente = input('Digite a opção: ')
                separador()
                
                if OpcaoMenuCliente == '1':
                    cliente = Clientes.registrarCliente(clientes)
                    clientes.append(cliente)
                    Clientes.salvarClientes(clientes, 'Dados/clientes.json')
                    separador()
                
                elif OpcaoMenuCliente == '2':
                    Clientes.listarClientes(clientes)
                    separador()

                elif OpcaoMenuCliente == '3':
                    Clientes.contarClientes(clientes)
                    separador()

                elif OpcaoMenuCliente == '4':
                    Clientes.atualizarClientes(clientes, 'Dados/clientes.json')
                    separador()

                elif OpcaoMenuCliente == '5':
                    Clientes.deletarCliente(clientes, 'Dados/clientes.json')
                    separador()
                    
                elif OpcaoMenuCliente == '0': 
                    print('Voltando!')
                    separador()
                    break
                
                else:
                    print('Opcão inválida!')
                    separador()
                
    elif OpcaoMenuPrincipal == '2': 
        if Animais is None:
            print('Não está disponível!\nVerifique o arquivo Dados/animais.json!')
            separador()
        else:
            while True:
                
                print('####----Gerenciar Animais----####')
                print(
                '1- Cadastrar novo Animal.' 
                '\n2- Lista Animais.' 
                '\n3- Quantidade de Animais cadastrados.' 
                '\n4- Atualizar Animal.'
                '\n5- Excluir Animal.'
                '\n0- Voltar ao menu inicial.'
                )
                separador()

                OpcaoMenuAnimais = input('Digite a opção: ').strip()
                separador()
                if OpcaoMenuAnimais == '1':
                        if clientes is None:
                            print('Gerenciamento de clientes indisponível. Não é possível vincular um dono.')
                        else:
                            registro = Animais.cadastroAnimais(animais, clientes)
                        if registro:
                            animais.append(registro)
                            Animais.salvarAnimais(animais, 'Dados/animais.json')
                            separador()
                            
                elif OpcaoMenuAnimais == '2':
                        Animais.listarAnimais(animais, clientes)
                        separador()

                elif OpcaoMenuAnimais == '3':
                        Animais.contarAnimais(animais)
                        separador()

                elif OpcaoMenuAnimais == '4':
                    Animais.atualizarAnimais(animais, clientes, 'Dados/animais.json')
                    separador()

                elif OpcaoMenuAnimais == '5':
                    Animais.deletarAnimal(animais, clientes, 'Dados/animais.json')
                    separador()
                            
                elif OpcaoMenuAnimais == '0': 
                        print('Voltando!')
                        separador()
                        break

                else:
                        print('Opcão inválida!')
                        print('Digite uma opção válida!')
                        separador()

    elif OpcaoMenuPrincipal == '3':
            if Produtos is None:
                print('Não está disponível!\nVerifique o arquivo Dados/produtos.json!')
                separador()
            
            else:
                while True:
                    print('####----Gerenciar Produtos----####')
                    print(
                        '1- Cadastrar novo produto.'
                        '\n2- Listar produtos.'
                        '\n3- Quantidade de Prdutos cadastrados.'
                        '\n4- Alterar produto.'
                        '\n5- Excluir produto.'
                        '\n6- Registrar uma venda.'
                        '\n7- Adicionar estoque.'
                        '\n0- Voltar ao menu inicial.'
                    )
                    separador()

                    OpcaoMenuProduto = input('Digite a opção: ')
                
                    separador()

                    if OpcaoMenuProduto == '1':
                        produto = Produtos.registrarProduto(Produtos)
                        Produtos.append(produto)
                        Produtos.salvarProduto(Produtos, 'Dados/produtos.json')
                        separador()


                    elif OpcaoMenuProduto == '2':
                        Produtos.listarProdutos(Produtos)
                        separador()    

                    elif OpcaoMenuProduto == '3':
                        Produtos.contarProdutos(Produtos)
                        separador()
        
                    elif OpcaoMenuProduto == '4':
                        Produtos.atualizarProduto(Produtos, 'Dados/produtos.json')
                        separador()

                    elif OpcaoMenuProduto == '5':
                         Produtos.deletarProduto(Produtos, 'Dados/produtos.json')
                         separador()

                    elif OpcaoMenuProduto == '6':
                        if Movimentacoes is None:
                            print('Não está disponível!\nVerifique o arquivo Dados/movimentacoes.json!')
                            separador()
                        
                        else:
                            Produtos.registraVenda(produtos, 'Dados/produtos.json', movimentacoes, 'Dados/movimentacoes.json')        
                            separador()

                    elif OpcaoMenuProduto == '7':
                         Produtos.adiconarEstoque(produtos, 'Dados/produtos.json', movimentacoes, 'Dados/movimentacoes.json')
                         separador()

                    elif OpcaoMenuProduto == '0':
                        print('Voltando!')
                        separador()
                        break

                    else:
                        print('Opção inválida!')
                        separador()
        

    elif OpcaoMenuPrincipal == '4':
        while True:
        
            print(
                '####----Relatórios----####'
                '\n1- Relatório de faturamento por período.'
                '\n2- Relatório de quantidade de vendas por período.'
                '\n3- Relatório de produtos vendidos por período.'
                '\n4- Relatório de estoque por período.'
                '\n5- Relatório de histórico de movimentações por período'
                '\n6- Relatório de histórico completo de movimentações'
                '\n0- Voltar.'
            )
            
            separador()

            OpcaoMenuRelatorios = input('Digite a opção: ')

            separador()

            if OpcaoMenuRelatorios == '1':
                Relatorios.relatorioFaturamento(movimentacoes) 
                separador()    

            elif OpcaoMenuRelatorios == '2':
                 Relatorios.relatorioQuantidadeVendas(movimentacoes)
                 separador()

            elif OpcaoMenuRelatorios == '3':
                 Relatorios.produtosVendidos(produtos, movimentacoes)
                 separador()

            elif OpcaoMenuRelatorios == '4':
                Relatorios.relatorioEstoque(produtos)
                separador()

            elif OpcaoMenuRelatorios == '5':
                Relatorios.relatorioHistorico(produtos, movimentacoes)
                separador()

            elif OpcaoMenuRelatorios == '6':
                Relatorios.historicoTotal(produtos, movimentacoes)
                separador()

            elif OpcaoMenuRelatorios == '0':
                 print('Voltando')
                 separador()
                 break

            else:
                 print('opção inválida!')
                 separador()
                  
    elif OpcaoMenuPrincipal == '0':
        print('Encerrando progama!')
        separador()
        break
    
    else:
        print('Opção inválida!')
        separador()