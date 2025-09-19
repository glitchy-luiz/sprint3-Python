# Relatório de Complexidade e Análise do Código de Gerenciamento de Insumos

Este relatório analisa o código fornecido para o gerenciamento de insumos em um hospital diagnóstico, detalhando a complexidade de cada função, as estruturas e algoritmos utilizados no contexto do problema, e as técnicas/tecnologias aplicadas, como busca binária, fila, pilha e ordenação Quick Sort.

## Feito por:
- Adolfo Kentaro Hada RM:556884
- Bruno Otavio Santos de Oliveira RM:556196
- Guilherme Flores Pereira de Almeida RM:554948
- Luiz Fernando de Aragão Souza RM:555561
- Marcello Freitas Moreira RM:557531

## Contexto do Problema

O sistema gerencia o consumo diário de insumos em unidades de diagnóstico, armazenando informações como nome, quantidade consumida, data de consumo e validade. Os insumos são organizados em uma lista de dicionários, e o programa utiliza:

- **Fila**: para manter a ordem cronológica de consumo (FIFO - First In, First Out).
- **Pilha**: para suportar a funcionalidade de "undo" (LIFO - Last In, First Out).
- **Busca Sequencial**: para localizar insumos por nome sem exigir ordenação prévia.
- **Busca Binária**: para buscas eficientes em uma lista ordenada por nome.
- **Quick Sort**: para ordenar insumos por quantidade ou validade, facilitando relatórios.

Abaixo, cada função é analisada em termos de complexidade, uso de estruturas/algoritmos e sua aplicação no contexto.

## Análise das Funções

### 1. Função `copiar_lista`

- **Complexidade**: O(n), onde n é o número de elementos na lista de insumos.
- A função itera sobre cada elemento da lista (O(n)) e, para cada um, copia suas chaves/valor (O(1) por dicionário, assumindo número fixo de chaves).
- **Estruturas/Algoritmos**: Iteração linear para cópia profunda de uma lista de dicionários.
- **Contexto**: Usada para criar uma cópia independente da lista `consumo_fila` antes de ordenações ou buscas binárias, evitando alterações na lista original. Isso é essencial para manter a integridade da ordem cronológica da fila.
- **Técnicas/Tecnologias**: Iteração linear, cópia profunda de estruturas de dados (dicionários).

### 2. Função `adicionar_insumo`

- **Complexidade**: O(1).
- A inserção no final da fila (`append` em `consumo_fila`) e na pilha (`append` em `undo_pilha`) são operações de tempo constante.
- **Estruturas/Algoritmos**:
  - Fila: O insumo é adicionado ao final de `consumo_fila`, respeitando a ordem cronológica de consumo (FIFO).
  - Pilha: O mesmo insumo é adicionado ao topo de `undo_pilha`, permitindo desfazer a última adição (LIFO).
- **Contexto**: Permite registrar novos consumos de insumos, mantendo a ordem de adição para relatórios cronológicos e possibilitando a reversão de adições acidentais.
- **Técnicas/Tecnologias**: Fila (FIFO), Pilha (LIFO), entrada de dados via `input`.

### 3. Função `undo_adicao`

- **Complexidade**: O(1).
- A remoção do topo da pilha (`pop` em `undo_pilha`) e do final da fila (`pop` em `consumo_fila`) são operações de tempo constante.
- **Estruturas/Algoritmos**:
  - Pilha: Utiliza `pop` para remover o último insumo adicionado, implementando a funcionalidade de "undo" (LIFO).
  - Verifica se o insumo removido da pilha corresponde ao último da fila, garantindo consistência.
- **Contexto**: Permite desfazer a última adição de insumo, útil para corrigir erros de entrada. A verificação garante que a operação de undo seja válida, mantendo a integridade das estruturas.
- **Técnicas/Tecnologias**: Pilha (LIFO), validação de consistência.

### 4. Função `busca_sequencial`

- **Complexidade**: O(n), onde n é o número de insumos na fila.
- A busca percorre linearmente a lista `consumo_fila` até encontrar o insumo ou atingir o fim.
- **Estruturas/Algoritmos**:
  - Busca Sequencial: Compara o nome buscado (case-insensitive) com cada insumo na lista.
- **Contexto**: Usada para localizar rapidamente um insumo por nome sem exigir ordenação prévia da lista. É adequada quando a lista é pequena ou não está ordenada, como no caso da fila cronológica.
- **Técnicas/Tecnologias**: Busca sequencial, comparação de strings.

### 5. Função `busca_binaria`

- **Complexidade**: O(n log n) para ordenação inicial + O(log n) para busca.
- A ordenação da lista copiada (usando `sorted`) tem complexidade O(n log n).
- A busca binária em si é O(log n), pois divide o espaço de busca pela metade a cada iteração.
- **Estruturas/Algoritmos**:
  - Busca Binária: Requer uma lista ordenada por nome (case-insensitive), criada a partir de uma cópia de `consumo_fila`.
  - A ordenação é feita usando a função `sorted` do Python, que implementa Timsort (O(n log n)).
- **Contexto**: Usada para buscas mais eficientes por nome em cenários onde a ordenação prévia é aceitável. É ideal para relatórios ou verificações rápidas em listas grandes, embora exija a criação de uma cópia ordenada.
- **Técnicas/Tecnologias**: Busca binária, ordenação (Timsort via `sorted`), cópia de lista.

### 6. Função `quick_sort`

- **Complexidade**: O(n log n) em média, O(n²) no pior caso (raro, com pivô mal escolhido).
- O algoritmo divide a lista em sublistas menores e maiores que o pivô, recursivamente, com O(log n) divisões em média e O(n) comparações por divisão.
- **Estruturas/Algoritmos**:
  - Quick Sort: Implementação recursiva que usa o primeiro elemento como pivô, dividindo a lista em elementos menores e maiores com base no critério (quantidade ou validade).
- **Contexto**: Usado para ordenar a lista de insumos por quantidade ou validade, permitindo relatórios ordenados. A escolha do primeiro elemento como pivô é simples, mas pode levar a O(n²) em listas quase ordenadas ou invertidas.
- **Técnicas/Tecnologias**: Quick Sort, recursão, ordenação por chave.

### 7. Função `ordenar_e_exibir`

- **Complexidade**: O(n log n).
- Chama `quick_sort`, que domina a complexidade com O(n log n).
- A cópia da lista (`copiar_lista`) é O(n), mas é ofuscada pela ordenação.
- **Estruturas/Algoritmos**:
  - Quick Sort: Ordena uma cópia da lista `consumo_fila` por quantidade ou validade.
  - Exibição linear dos resultados ordenados.
- **Contexto**: Gera relatórios ordenados para análise, como identificar insumos com maior consumo ou próximos do vencimento. A cópia garante que a fila original permaneça inalterada.
- **Técnicas/Tecnologias**: Quick Sort, cópia de lista, exibição de dados.

### 8. Função `exibir_fila`

- **Complexidade**: O(n).
- Itera linearmente sobre `consumo_fila` para exibir cada insumo.
- **Estruturas/Algoritmos**:
  - Fila: Exibe os insumos na ordem cronológica de adição (FIFO).
- **Contexto**: Mostra a sequência de consumos, útil para auditorias ou rastreamento do uso diário de insumos.
- **Técnicas/Tecnologias**: Fila (FIFO), iteração linear.

### 9. Função `exibir_pilha`

- **Complexidade**: O(n).
- Cria uma lista reversa da pilha (`undo_pilha`) com iteração linear e exibe os elementos.
- **Estruturas/Algoritmos**:
  - Pilha: Exibe os insumos na ordem inversa de adição (LIFO), simulando o comportamento de desfazer ações.
- **Contexto**: Permite visualizar o histórico de adições que podem ser desfeitas, útil para monitoramento de alterações recentes.
- **Técnicas/Tecnologias**: Pilha (LIFO), iteração linear.

### 10. Função `menu`

- **Complexidade**: Depende da função chamada (varia de O(1) a O(n log n)).
- A própria função `menu` tem complexidade O(1) para leitura de entrada e seleção de opções, mas invoca outras funções com complexidades específicas.
- **Estruturas/Algoritmos**:
  - Interface de usuário baseada em menu interativo.
  - Integra todas as funcionalidades (adição, undo, buscas, ordenação, exibição).
- **Contexto**: Serve como a interface principal, permitindo ao usuário interagir com o sistema de forma intuitiva. Cada opção chama uma função específica, conectando as estruturas de dados e algoritmos


## Técnicas/Tecnologias

- **Interface de linha de comando**: Utilizada para interação com o usuário.
- **Controle de fluxo**: Gerencia o fluxo das operações dentro do sistema.

## Resumo das Técnicas e Tecnologias Utilizadas

- **Fila (FIFO)**: Implementada em `consumo_fila` para manter a ordem cronológica de consumo, usada em `adicionar_insumo` e `exibir_fila`.
- **Pilha (LIFO)**: Implementada em `undo_pilha` para suportar a funcionalidade de "undo", usada em `adicionar_insumo`, `undo_adicao` e `exibir_pilha`.
- **Busca Sequencial**: Usada em `busca_sequencial` para localizar insumos por nome em listas não ordenadas.
- **Busca Binária**: Usada em `busca_binaria` para buscas eficientes em uma lista ordenada por nome.
- **Quick Sort**: Implementado em `quick_sort` e usado em `ordenar_e_exibir` para relatórios ordenados por quantidade ou validade.
- **Cópia de Lista**: Usada em `copiar_lista` para preservar a lista original em operações de ordenação e busca binária.
- **Entrada/Saída**: Interface de linha de comando no `menu` para interação com o usuário.

## Conclusão

O código utiliza estruturas de dados e algoritmos clássicos de forma eficaz para gerenciar insumos em um hospital diagnóstico. A fila e a pilha garantem organização cronológica e reversibilidade, enquanto as buscas sequencial e binária oferecem flexibilidade para localizar insumos. O Quick Sort permite relatórios ordenados, e a cópia de listas assegura a integridade dos dados originais. A complexidade varia de O(1) para operações simples (adição, undo) a O(n log n) para ordenações e buscas binárias, adequada para o contexto de gerenciamento de insumos.
