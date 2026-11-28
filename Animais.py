from dataclasses import dataclass

# Separador de linhas
def linha(caracter):
    print('=' * caracter)
###########################################
# Registro de animais
@dataclass
class REGISTROANIMAIS:
    nomeAnimal: str = ''
    especieAnimal: str = ''
    idadeAnimal: str = ''

###########################################
# Cadastro de animais
def cadastroAnimais():
    registro = REGISTROANIMAIS()
    while True:
        #cadastro nome do animal
        nome = input('Digite o nome do animal, ou "Voltar" para retornar ao menu: ').strip().lower()

        if nome =='voltar':
            print('Voltando!')
            return
        elif nome:
            registro.nomeAnimal = nome
            break
        else:
            print('O nome não pode ficar vazio!')

    while True:
        #cadastro especie do animal
        especie = input('Digite a especie do Animal (Ex: Gato, Cachorro, etc): ').strip().lower()
        if especie:
            registro.especieAnimal = especie
            break
        else: 
            print('Digite uma especie!')

    while True: 
        #cadastro idade do animal
        idade = input('Digite a idade do animal: ').strip()
        if idade.isdigit():
            registro.idadeAnimal = str(idade)
            break
        else: 
            print('Digite apenas numeros!')
    print('Animal registrado com sucesso!')
    return registro
        
###########################################
# Listar animais
def listarAnimais(lista):
    if len(lista) == 0:
        print('Sem animais cadastrados!')
    else:
        for i in range(len(lista)):
            print(f'Animal {i + 1}. Nome: {lista[i].nomeAnimal}')
            print(f'Especie: {lista[i].especieAnimal}')
            print(f'Idade: {lista[i].idadeAnimal} anos')

###########################################
# Contar animais
def contarAnimais(lista):
    print(len(lista))
    print('Total de animais cadastrados!')