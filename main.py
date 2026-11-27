import Clientes
import Animais 
def separador():
    print(f'\n{50*'-'}\n')

clientes = Clientes.carregarClientes()
animais = []

while True:
    print('####----SISTEMA PETSHOP----####')
    print('1- Gerenciar clientes.' \
    '\n2- Gerenciar animais.' \
    '\n3- Gerenciar produtos.' \
    '\n0- Sair.')
    
    separador()
    
    OpcaoMenuPrincipal = input('Digite a opção: ').strip()
    
    separador()

    if OpcaoMenuPrincipal == '1':
        while True:
            print('####----Gerenciar Clientes----####')
            print('1- Cadastrar novo cliente.' \
            '\n2- Listar clientes.' \
            '\n3- Quantidade de clientes cadastrados.' \
            '\n4- Atualizar Cliente.' \
            '\n5- Excluir cliente.'
            '\n0- Voltar ao menu inicial.')
            separador()
            
            OpcaoMenuCliente = input('Digite a opção: ')
            separador()
            
            if OpcaoMenuCliente == '1':
                cliente = Clientes.registrarCliente()
                clientes.append(cliente)
                Clientes.salvarClientes(clientes)
                print('Cliente registrado com sucesso!')
                separador()
            
            elif OpcaoMenuCliente == '2':
                Clientes.listarClientes(clientes)
                separador()

            elif OpcaoMenuCliente == '3':
                Clientes.contarClientes(clientes)
                separador()

            elif OpcaoMenuCliente == '4':
                Clientes.atualizarClientes(clientes)
                separador()

            elif OpcaoMenuCliente == '5':
                Clientes.deletarCliente(clientes)
                separador()
                
            elif OpcaoMenuCliente == '0': 
                print('Voltando!')
                separador()
                break
            
            else:
                print('Opcão inválida!')
                separador()
                
    elif OpcaoMenuPrincipal == '2': 

        while True:
            separador()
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
                    registro = Animais.cadastroAnimais()
                    if registro:
                            animais.append(registro)
                    separador()
                        
            elif OpcaoMenuAnimais == '2':
                    Animais.listarAnimais(animais)
                    separador()

            elif OpcaoMenuAnimais == '3':
                    Animais.contarAnimais(animais)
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
        print('Área em desenvolvimento!')
    elif OpcaoMenuPrincipal == '0':
        print('Encerrando progama!')
        break
    else:
        print('Opção inválida!')
