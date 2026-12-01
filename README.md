# Sistema de Gestão de Pagamentos Condominiais

> **Trabalho acadêmico — M3: Banco de Dados**  
> **Instituição:** Universidade do Vale do Itajaí  
> **Curso / disciplina:** Ciência da Computação  
> **Professor(a):** Rafael Gonçalves  
> **Integrantes:** Vitor Costa, Fernando Nunes e Vitor Silvera  

## 1. Apresentação

Este projeto consiste no desenvolvimento de um sistema para gerenciamento de pagamentos de mensalidades condominiais. A aplicação permite manter os registros de pagadores, unidades e pagamentos, além de consultar os pagamentos cadastrados e recuperar o arquivo PDF de comprovante associado a um pagamento.

O trabalho foi desenvolvido como atividade acadêmica da disciplina de Banco de Dados. Seu objetivo é aplicar conceitos de modelagem relacional, integridade referencial, procedimentos armazenados, gatilhos (*triggers*) e integração de uma aplicação Python com o SGBD MySQL.

## 2. Objetivos

### 2.1 Objetivo geral

Desenvolver uma aplicação com interface de linha de comando (CLI) integrada a um banco de dados MySQL para registrar e consultar informações relacionadas às mensalidades de um condomínio.

### 2.2 Objetivos específicos

- Cadastrar, listar e excluir pagadores.
- Cadastrar, listar e excluir unidades condominiais.
- Cadastrar, listar e excluir pagamentos.
- Armazenar o comprovante de pagamento em formato PDF no banco de dados, utilizando um campo BLOB.
- Consultar os pagamentos em ordem crescente de ano e mês de referência.
- Permitir a recuperação e visualização do comprovante a partir do código do pagamento.
- Aplicar procedimentos armazenados nas operações de inserção e exclusão.
- Utilizar um trigger para atribuir automaticamente a data de registro de um pagamento.

## 3. Requisitos do trabalho

Os requisitos abaixo sintetizam o enunciado acadêmico que orienta a implementação.

### 3.1 Requisitos funcionais

| Código | Descrição |
|---|---|
| RF01 | Manter os registros de pagamentos de mensalidades condominiais. |
| RF02 | Manter os registros de pagadores. |
| RF03 | Manter os registros de unidades. |
| RF04 | Permitir baixar o comprovante PDF de um pagamento a partir de seu código e disponibilizar o arquivo para visualização. |
| RF05 | Listar os pagamentos ordenados primeiro pelo ano de referência e depois pelo mês, exibindo os dados do pagamento e substituindo o identificador do pagador por seu nome. |

Neste trabalho, “manter registros” compreende inserir novos registros, listar os registros existentes e excluir um registro pelo seu identificador.

### 3.2 Requisitos não funcionais

| Código | Descrição |
|---|---|
| RNF01 | Utilizar o SGBD MySQL. |
| RNF02 | Disponibilizar uma interface de interação com o usuário. |
| RNF03 | Implementar a aplicação em Python, Node.js ou Java. |
| RNF04 | Não utilizar frameworks de ORM. |
| RNF05 | Realizar inserções e exclusões por chamadas a stored procedures. |
| RNF06 | Atribuir a data de registro do pagamento por meio de um trigger. |

## 4. Modelo de dados

O banco de dados organiza as informações em três entidades principais.

### 4.1 Pagador (`Payer`)

Armazena os dados de identificação e contato do responsável pelo pagamento.

| Campo | Finalidade |
|---|---|
| `numIdentificator` | Identificador do pagador, gerado pelo banco. |
| `firstName` | Primeiro nome. |
| `lastName` | Sobrenome. |
| `email` | E-mail de contato. |
| `phone` | Telefone de contato. |

O identificador é utilizado como chave referenciada pelos pagamentos.

### 4.2 Unidade (`Unity`)

Armazena as unidades vinculadas ao condomínio.

| Campo | Finalidade |
|---|---|
| `numIdentificator` | Identificador da unidade, gerado pelo banco. |
| `location` | Localização ou descrição da unidade. |

### 4.3 Pagamento (`CondominiumPayment`)

Armazena os dados referentes a cada pagamento condominial.

| Campo | Finalidade |
|---|---|
| `cpId` | Identificador do pagamento, gerado pelo banco. |
| `paymentDate` | Data em que o pagamento foi realizado. |
| `comprovante` | Arquivo PDF armazenado em formato BLOB. |
| `yearRef` | Ano de referência da mensalidade. |
| `monthRef` | Mês de referência da mensalidade. |
| `payer` | Identificador do pagador relacionado ao pagamento. |
| `unity` | Identificador da unidade relacionada ao pagamento. |
| `registerDate` | Data de registro no sistema, atribuída pelo trigger. |

As chaves estrangeiras de `payer` e `unity` asseguram que um pagamento esteja associado a registros existentes nas tabelas `Payer` e `Unity`.

## 5. Tecnologias utilizadas

- **Python:** implementação da interface CLI e da camada de acesso a dados.
- **MySQL:** armazenamento relacional e aplicação das restrições de integridade.
- **MySQL Connector/Python:** comunicação entre a aplicação Python e o MySQL.

A aplicação utiliza SQL diretamente por meio do conector, sem framework de ORM.

## 6. Organização do projeto

A organização abaixo representa a separação lógica utilizada na aplicação. Ajuste os nomes caso os arquivos do repositório estejam organizados de outra maneira.

```text
.
├── main.py          # Ponto de entrada da aplicação
├── cli.py           # Menus e interação com o usuário
├── connector.py     # Conexão MySQL e operações de acesso a dados
├── constants.py     # Textos e opções dos menus
├── sql/
│   ├── schema.sql   # Criação do banco e das tabelas
│   ├── triggers.sql # Gatilhos do banco de dados
│   └── procedures.sql
│                    # Procedures de inserção e exclusão
└── README.md
```

### Responsabilidades dos módulos Python

- `main.py`: inicializa a aplicação e inicia a CLI.
- `cli.py`: coleta entradas, apresenta menus e exibe os resultados das operações.
- `connector.py`: centraliza a conexão com o MySQL e executa consultas e chamadas às procedures.
- `constants.py`: concentra os textos dos menus para evitar sua repetição no código.

A classe `MySqlConnection` utiliza o padrão Singleton para centralizar a instância de conexão utilizada pela aplicação.

## 7. Banco de dados e regras de implementação

### 7.1 Stored procedures

As inserções e exclusões são realizadas por procedimentos armazenados, conforme o requisito RNF05.

| Operação | Entidade | Procedure |
|---|---|---|
| Inserção | Pagador | `insertPayer` |
| Inserção | Unidade | `insertUnity` |
| Inserção | Pagamento | `insertCondominiumPayment` |
| Exclusão | Pagador | `deletePayer` |
| Exclusão | Unidade | `deleteUnity` |
| Exclusão | Pagamento | `deleteCondominiumPayment` |

A aplicação envia os parâmetros na mesma ordem declarada em cada procedure. Para `insertCondominiumPayment`, a ordem é:

1. `paymentDate`
2. `comprovante`
3. `yearRef`
4. `monthRef`
5. `payer`
6. `unity`

Os identificadores gerados automaticamente e a data de registro não são solicitados na CLI nem enviados na inserção do pagamento.

### 7.2 Trigger de data de registro

A data de registro de um pagamento deve ser atribuída pelo trigger do banco de dados, conforme RNF06. Dessa forma, a aplicação não define manualmente o valor de `registerDate`.

> beforeInsertPayment

### 7.3 Integridade referencial

Cada pagamento deve referenciar um pagador e uma unidade já cadastrados. Por isso, ao registrar um pagamento, os identificadores informados em `payer` e `unity` precisam existir nas respectivas tabelas.

A aplicação deve apresentar os registros disponíveis ou orientar o usuário a consultar os identificadores antes de cadastrar o pagamento.

## 8. Pré-requisitos

Antes de executar o sistema, é necessário ter:

- Python instalado.
- MySQL Server em execução.
- Um banco de dados criado com as tabelas, chaves estrangeiras e demais restrições do projeto.
- As stored procedures de inserção e exclusão criadas no banco.
- O trigger responsável por preencher a data de registro criado e associado à tabela de pagamentos.
- Um usuário MySQL com permissões necessárias para consultar tabelas e executar as procedures.
- O pacote `mysql-connector-python` instalado no ambiente Python.

## 9. Configuração e instalação

### 9.1 Obter o projeto

Clone o repositório ou obtenha os arquivos do projeto:

```bash
git clone <URL_DO_REPOSITORIO>
cd <DIRETORIO_DO_PROJETO>
```

Se o projeto já estiver disponível localmente, entre diretamente no diretório que contém `main.py`.

### 9.2 Instalar a dependência Python

Recomenda-se utilizar um ambiente virtual:

```bash
python -m venv .venv
```

Ativação no Linux:

```bash
source .venv/bin/activate
```

Ativação no Windows:

```powershell
.venv\Scripts\activate
```

Instale o conector:

```bash
pip install mysql-connector-python
```

### 9.3 Preparar o banco de dados

Execute os scripts SQL do projeto na ordem adequada:

1. Criação do banco de dados e das tabelas.
2. Definição das chaves primárias, chaves estrangeiras e demais restrições.
3. Criação do trigger de data de registro.
4. Criação das stored procedures.

Os nomes e caminhos dos scripts devem ser ajustados à estrutura real do repositório.

**Atenção:** o nome do banco deve ser idêntico em todos os pontos da configuração. A implementação deve utilizar o mesmo identificador no comando `CREATE DATABASE`/`USE` e no parâmetro `database` da conexão Python.

### 9.4 Configurar a conexão

Configure no módulo de conexão os seguintes parâmetros:

- Host do servidor MySQL.
- Usuário da aplicação.
- Senha do usuário.
- Nome do banco de dados.

Não publique senhas, credenciais ou outros segredos no repositório. Para uma versão compartilhada, prefira variáveis de ambiente ou um arquivo de configuração local ignorado pelo Git.

## 10. Execução

Com o banco configurado e a dependência instalada, execute:

```bash
python main.py
```

A aplicação apresenta um menu principal com as opções:

| Opção | Funcionalidade |
|---|---|
| 1 | Gerenciar pagadores |
| 2 | Gerenciar unidades |
| 3 | Gerenciar pagamentos |
| 4 | Baixar comprovante |
| 5 | Listar pagamentos |
| 0 | Encerrar o sistema |

Nos menus de gerenciamento, o usuário pode inserir, excluir e listar os registros da entidade selecionada.

### 10.1 Cadastro de pagamento

Para cadastrar um pagamento, o usuário informa:

- Data do pagamento no formato `AAAA-MM-DD`.
- Caminho do comprovante PDF, quando disponível.
- Ano de referência.
- Mês de referência.
- Identificador de um pagador existente.
- Identificador de uma unidade existente.

O comprovante é lido em modo binário antes de ser enviado ao banco. Quando não houver arquivo, a aplicação pode enviar `NULL / None`.

Os identificadores do pagamento e a data de registro são preenchidos pelo banco, conforme a definição do schema e do trigger.

### 10.2 Listagem de pagamentos

A listagem apresenta os pagamentos ordenados por:

1. Ano de referência (`yearRef`).
2. Mês de referência (`monthRef`).

O identificador do pagador é substituído pelo nome correspondente, obtido por meio de uma junção entre `CondominiumPayment` e `Payer`.

### 10.3 Download do comprovante

O usuário informa o código (`cpId`) do pagamento. A aplicação consulta o BLOB armazenado, grava o conteúdo em um arquivo PDF no caminho escolhido e tenta abrir o arquivo para visualização.

## 11. Dados para teste

Caso sejam utilizados registros fictícios para demonstração, eles devem ser identificados como dados de teste, não como dados reais de moradores ou pagamentos.

Um script de carga inicial pode ser disponibilizado separadamente, por exemplo:

```text
sql/
└── seed.sql
```

A carga de teste deve respeitar as chaves estrangeiras e as regras de integridade do banco. Os pagamentos de teste precisam referenciar pagadores e unidades previamente cadastrados.

## 12. Testes e validação

Para verificar o funcionamento do sistema, recomenda-se executar ao menos os seguintes cenários:

| Cenário | Resultado esperado |
|---|---|
| Inserir um pagador | Registro criado por `insertPayer`. |
| Listar pagadores | Registros existentes exibidos na CLI. |
| Excluir um pagador | Exclusão executada por `deletePayer`, respeitando as referências existentes. |
| Inserir uma unidade | Registro criado por `insertUnity`. |
| Listar unidades | Registros existentes exibidos na CLI. |
| Excluir uma unidade | Exclusão executada por `deleteUnity`, respeitando as referências existentes. |
| Inserir um pagamento válido | Registro criado e associado a um pagador e a uma unidade existentes. |
| Inserir pagamento com pagador inexistente | Operação rejeitada pela chave estrangeira. |
| Listar pagamentos | Registros ordenados por ano e mês, com nome do pagador. |
| Baixar comprovante existente | Arquivo PDF gravado e disponibilizado para visualização. |
| Consultar pagamento sem comprovante | Sistema informa que não há comprovante disponível. |
| Conferir `registerDate` | Data preenchida automaticamente pelo trigger. |

## 13. Limitações e considerações

- O sistema depende de um servidor MySQL acessível e corretamente configurado.
- O cadastro de pagamentos depende da existência prévia do pagador e da unidade referenciados.
- O download do comprovante depende de o pagamento possuir um BLOB válido.
- O conteúdo do comprovante é armazenado no banco de dados; arquivos de teste devem ser PDFs válidos.
- A interface é baseada em terminal (CLI), sem interface gráfica.
- A aplicação foi desenvolvida para atender ao escopo do trabalho acadêmico, não devendo ser considerada, sem validações adicionais, um sistema pronto para uso em um condomínio real.

## 15. Referências

- Enunciado do trabalho **M3 – Banco de Dados**, fornecido pelo(a) professor(a).
- MySQL. *MySQL 8.4 Reference Manual*. Disponível em: <https://dev.mysql.com/doc/refman/8.4/en/>.
- Oracle. *MySQL Connector/Python Developer Guide*. Disponível em: <https://dev.mysql.com/doc/connector-python/en/>.
