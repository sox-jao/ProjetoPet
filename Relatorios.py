from datetime import datetime

def separador():
    print(f"\n{50*'-'}\n")

def solicitarPeriodo():
    print('Periodo de pesquisa.')
    while True:
        dataInicial = input('Digite a data inicial: ').strip()

        try:
            dataInicialCovertida = datetime.strptime(dataInicial, '%d/%m/%Y')
            break
        
        except ValueError:
            print('Data inválida. Utilize DD/MM/AAAA')

    while True:
        dataFinal = input('Digite a data final: ').strip()

        try:
            dataFinalCovertida = datetime.strptime(dataFinal, '%d/%m/%Y')

        except ValueError:
            print('Data inválida. Utilize DD/MM/AAAA')
            continue

        if dataInicialCovertida <= dataFinalCovertida:
            return(dataInicialCovertida, dataFinalCovertida)

        else:
            print('A data inicial não pode ser posterior à data final.')

def filtrarMovimentacoes(lista, dataInicial, dataFinal):
    resultados = []

    for movimentacao in lista:
        data = datetime.strptime(movimentacao.Data, '%d/%m/%Y')

        if dataInicial <= data <= dataFinal:
            resultados.append(movimentacao)
            
    return resultados

def relatorioFaturamento(lista):
    dataInicial, dataFinal = solicitarPeriodo()
    separador()
    datasFiltrados = filtrarMovimentacoes(lista, dataInicial, dataFinal)

    total = 0
    for valor in datasFiltrados:
        if valor.TipoMovimentacao == 'Venda':
            total += valor.ValorTotal

    print(
        f'Relatório de faturamento.'
        f'\nFaturamento Total: R${total:.2f}'
    )

def relatorioQuantidadeVendas(lista):
    dataInicial, dataFinal = solicitarPeriodo()
    separador()
    datasFiltrados = filtrarMovimentacoes(lista, dataInicial, dataFinal)

    total = 0
    for venda in datasFiltrados:
        if venda.TipoMovimentacao == 'Venda':
            total += 1

    print(
        f'Relatório de vendas.'
        f'\nVenda: {total} vendas feitas nesse período.' 
    )

def produtosVendidos(listaProdutos, listaMovimentacoes):
    dataInicial, dataFinal = solicitarPeriodo()
    separador()
    datasFiltrados = filtrarMovimentacoes(listaMovimentacoes, dataInicial, dataFinal)

    for produto in listaProdutos:
        totalVendas = 0
        faturamentoTotalProduto = 0
        for movimentacao in datasFiltrados:
            if produto.IDProduto == movimentacao.IDProduto:

                if movimentacao.TipoMovimentacao == 'Venda':
                    totalVendas += movimentacao.Quantidade
                    faturamentoTotalProduto += movimentacao.ValorTotal

        print(
            f'Produto: {produto.NomeProduto}'
            f'\nTotal de vendas: {totalVendas}'
            f'\nFaturamento total com produto: R${faturamentoTotalProduto:.2f}')
        print(f"\n{25*'-='}")

def relatorioEstoque(lista):
    for produto in lista:
        if produto.EstoqueAtual == 0:
            print(
                f'Produto: {produto.NomeProduto}.'
                f'\nEstoque atual: {produto.EstoqueAtual}'
                f'\nSituação: Sem estoque.'
            )
            separador()
    
        elif produto.EstoqueAtual <= produto.EstoqueMinimo:
            print(
                f'Produto: {produto.NomeProduto}.'
                f'\nEstoque atual: {produto.EstoqueAtual}'    
                f'\nSituação: Estoque baixo.'
            )
            separador()

        else:
            print(
                f'Produto: {produto.NomeProduto}.'
                f'\nEstoque atual: {produto.EstoqueAtual}'
                f'\nSituação: Estoque normal.'
            )

def relatorioHistorico(listaProdutos, listaMovimentacoes):
    dataInicial, dataFinal = solicitarPeriodo()
    separador()
    datasFiltradas = filtrarMovimentacoes(listaMovimentacoes, dataInicial, dataFinal)

    for movimentacao in datasFiltradas:
        for produto in listaProdutos:
            if produto.IDProduto == movimentacao.IDProduto:
                print(
                    f'ID do produto: {produto.IDProduto}'
                    f'\nID da movimentação: {movimentacao.IDMovimentacao}'
                    f'\nProduto: {produto.NomeProduto}'
                    f'\nTipo: {movimentacao.TipoMovimentacao}'
                    f'\nQuantidade: {movimentacao.Quantidade}'
                    f'\nData: {movimentacao.Data}'
                )

def historicoTotal(listaProdutos, listaMovimentacoes):
    produto = listaProdutos
    for movimentacao in listaMovimentacoes:
        for produto in listaProdutos:
            if produto.IDProduto == movimentacao.IDProduto:
                print(
                    f'ID do produto: {produto.IDProduto}'
                    f'\nID da movimentação: {movimentacao.IDMovimentacao}'
                    f'\nProduto: {produto.NomeProduto}'
                    f'\nTipo: {movimentacao.TipoMovimentacao}'
                    f'\nQuantidade: {movimentacao.Quantidade}'
                    f'\nData: {movimentacao.Data}\n'
                )