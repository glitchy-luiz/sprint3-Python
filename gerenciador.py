# Projeto de Gerenciamento de Insumos em Python
# Este programa simula o gerenciamento de consumo diário de insumos em unidades de diagnóstico.
# Usa estruturas como fila (para consumo cronológico), pilha (para undo de adições), buscas sequencial e binária,
# e algoritmos de ordenação Quick Sort e Merge Sort.
# Tudo em um único arquivo, sem classes.
# Dados são armazenados em uma lista de dicionários, representando insumos com nome, quantidade consumida, data de consumo e validade.

# Estruturas de dados principais
consumo_fila = []
undo_pilha = []

# Insumos de teste iniciais
insumos_teste = [
    {'nome': 'Reagente A', 'quantidade': 5, 'data_consumo': '2023-01-01', 'validade': '2024-01-01'},
    {'nome': 'Descartavel B', 'quantidade': 10, 'data_consumo': '2023-02-01', 'validade': '2024-02-01'},
    {'nome': 'Reagente C', 'quantidade': 3, 'data_consumo': '2023-03-01', 'validade': '2024-03-01'},
    {'nome': 'Descartavel D', 'quantidade': 7, 'data_consumo': '2023-04-01', 'validade': '2024-04-01'}
]

# Inicializar com insumos de teste
for insumo in insumos_teste:
    consumo_fila.append(insumo)
    undo_pilha.append(insumo)


# Complexidade: O(1)
# Técnicas: Fila (append), Pilha (append)
def adicionar_insumo():
    nome = input("Nome do insumo: ")
    quantidade = int(input("Quantidade consumida: "))
    data_consumo = input("Data de consumo (YYYY-MM-DD): ")
    validade = input("Data de validade (YYYY-MM-DD): ")
    insumo = {
        'nome': nome,
        'quantidade': quantidade,
        'data_consumo': data_consumo,
        'validade': validade
    }
    consumo_fila.append(insumo)
    undo_pilha.append(insumo)
    print("Insumo adicionado com sucesso.")


# Complexidade: O(1)
# Técnicas: Pilha (pop)
def undo_adicao():
    if undo_pilha:
        ultimo = undo_pilha.pop()
        if consumo_fila and consumo_fila[-1] == ultimo:
            consumo_fila.pop()
            print("Undo realizado: último insumo removido.")
        else:
            print("Erro ao desfazer: insumo não encontrado na fila.")
    else:
        print("Nada para desfazer.")


# Complexidade: O(n)
# Técnicas: Busca sequencial
def busca_sequencial(nome):
    for i in range(len(consumo_fila)):
        if consumo_fila[i]['nome'].lower() == nome.lower():
            return i, consumo_fila[i]
    return None, None


# Complexidade: O(log n)
# Técnicas: Busca binária (requer lista ordenada por nome)
def busca_binaria(nome):
    # Criar cópia ordenada por nome
    copia = copiar_lista(consumo_fila)
    copia = merge_sort(copia, 'nome')

    i_menor = 0
    i_maior = len(copia) - 1
    while i_menor <= i_maior:
        i_meio = (i_menor + i_maior) // 2
        if copia[i_meio]['nome'].lower() == nome.lower():
            return i_meio, copia[i_meio]
        elif copia[i_meio]['nome'].lower() > nome.lower():
            i_maior = i_meio - 1
        else:
            i_menor = i_meio + 1
    return None, None


# Complexidade: O(n log n)
# Técnicas: Quick Sort
def quick_sort(lista, chave):
    if len(lista) <= 1:
        return lista
    pivot = lista[0]
    menores = []
    maiores = []
    for elemento in lista[1:]:
        if elemento[chave] < pivot[chave]:
            menores.append(elemento)
        else:
            maiores.append(elemento)
    menores = quick_sort(menores, chave)
    maiores = quick_sort(maiores, chave)
    return menores + [pivot] + maiores


# Complexidade: O(n log n)
# Técnicas: Merge Sort
def merge_sort(lista, chave):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    esquerda = merge_sort(lista[:meio], chave)
    direita = merge_sort(lista[meio:], chave)
    return merge(esquerda, direita, chave)


# Complexidade: O(n)
# Técnicas: Merge para Merge Sort
def merge(esquerda, direita, chave):
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if esquerda[i][chave] <= direita[j][chave]:
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado


# Complexidade: O(n)
# Técnicas: Cópia de lista
def copiar_lista(lista):
    return [dict(item) for item in lista]


# Complexidade: O(n log n)
# Técnicas: Ordenação (Quick Sort ou Merge Sort)
def ordenar_e_exibir(criterio, metodo):
    copia = copiar_lista(consumo_fila)
    if criterio not in ['quantidade', 'validade', 'nome']:
        print("Critério inválido.")
        return
    if metodo == 'quick':
        sorted_list = quick_sort(copia, criterio)
        print(f"Lista ordenada por {criterio} usando quick sort:")
    else:
        sorted_list = merge_sort(copia, criterio)
        print(f"Lista ordenada por {criterio} usando merge sort:")
    for insumo in sorted_list:
        print(insumo)


# Complexidade: O(n)
# Técnicas: Exibição de fila
def exibir_fila():
    print("Fila de consumos (ordem cronológica):")
    for insumo in consumo_fila:
        print(insumo)


# Complexidade: O(n)
# Técnicas: Exibição de pilha
def exibir_pilha():
    print("Pilha de undo (últimos adicionados primeiro):")
    pilha_reversa = []
    for i in range(len(undo_pilha) - 1, -1, -1):
        pilha_reversa.append(undo_pilha[i])
    for insumo in pilha_reversa:
        print(insumo)


# Menu principal
def menu():
    while True:
        print("\nMenu de Opções:")
        print("1. Adicionar insumo")
        print("2. Undo última adição")
        print("3. Busca sequencial por nome")
        print("4. Busca binária por nome")
        print("5. Ordenar por Quick Sort (quantidade ou validade)")
        print("6. Ordenar por Merge Sort (quantidade ou validade)")
        print("7. Exibir fila de consumos")
        print("8. Exibir pilha de undo")
        print("9. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            adicionar_insumo()
        elif opcao == '2':
            undo_adicao()
        elif opcao == '3':
            nome = input("Nome para busca sequencial: ")
            idx, insumo = busca_sequencial(nome)
            if insumo:
                print(f"Encontrado no índice {idx}: {insumo}")
            else:
                print("Não encontrado.")
        elif opcao == '4':
            nome = input("Nome para busca binária: ")
            idx, insumo = busca_binaria(nome)
            if insumo:
                print(f"Encontrado no índice (ordenado) {idx}: {insumo}")
            else:
                print("Não encontrado.")
        elif opcao == '5':
            criterio = input("Critério (quantidade ou validade): ")
            ordenar_e_exibir(criterio, metodo='quick')
        elif opcao == '6':
            criterio = input("Critério (quantidade ou validade): ")
            ordenar_e_exibir(criterio, metodo='merge')
        elif opcao == '7':
            exibir_fila()
        elif opcao == '8':
            exibir_pilha()
        elif opcao == '9':
            break
        else:
            print("Opção inválida.")


menu()
