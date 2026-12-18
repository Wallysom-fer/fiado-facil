# FiadoFácil

*Trilha 09 — Fiado*
*Sistema web para gerenciamento de vendas fiadas em pequenos estabelecimentos comerciais.*

## Sobre o projeto

O FiadoFácil é um sistema web desenvolvido com o propósito de auxiliar pequenos comerciantes no gerenciamento de vendas fiadas, proporcionando uma maneira mais prática e organizada de registrar compras, acompanhar pagamentos e controlar os valores pendentes de seus clientes.

A proposta é digitalizar o controle dessas operações, frequentemente realizado por meio de cadernos e anotações manuais, centralizando as informações em um único sistema.

## Problema identificado

Em pequenos estabelecimentos comerciais, como mercearias e mercadinhos, é comum a realização de vendas fiadas, nas quais os clientes efetuam o pagamento posteriormente. Entretanto, o controle dessas operações costuma ser feito manualmente, por meio de cadernos, folhas ou outras formas de anotação.

Esse método pode dificultar o acompanhamento das dívidas, a consulta ao histórico de compras e pagamentos e a identificação dos valores pendentes. Além disso, a quantidade crescente de registros pode contribuir para erros, perda de informações e desorganização.

Diante desse cenário, identificamos a necessidade de uma solução que facilite o gerenciamento dessas operações e contribua para a organização financeira dos pequenos comerciantes.

## Justificativa

A escolha do problema surgiu da observação de uma prática comum em pequenos comércios: a venda fiada e o controle manual das dívidas dos clientes.

Embora seja uma prática presente no cotidiano desses estabelecimentos, a ausência de ferramentas adequadas pode tornar o acompanhamento das movimentações trabalhoso e dificultar o controle dos valores a receber.

Nesse contexto, o FiadoFácil propõe uma alternativa digital, simples e acessível para organizar essas informações, reduzir a dependência de registros físicos e facilitar o gerenciamento das vendas fiadas.

## Objetivos

### Objetivo geral

Desenvolver um sistema web que facilite o gerenciamento de vendas fiadas, permitindo que pequenos comerciantes organizem seus clientes, registrem compras e pagamentos e acompanhem os valores pendentes.

### Objetivos específicos

- Permitir o cadastro e gerenciamento de clientes.
- Registrar compras realizadas na modalidade fiado.
- Registrar pagamentos parciais ou totais.
- Consultar o histórico de compras e pagamentos de cada cliente.
- Acompanhar os saldos devedores.
- Disponibilizar um painel com informações resumidas sobre as movimentações financeiras.

## Integrantes

- Antônio Wallysom Fernandes Oliveira
- Pedro Henrique de Aquino Carvalho 
- Pedro Rômulo Soares de Souza

## Tecnologias

- Python
- FastAPI
- React
- PostgreSQL

## Configuração

### Pré-requisitos

Git, Docker, Python 3.11+ com [uv](https://docs.astral.sh/uv/) e Node.js.

### Opção 1: tudo pelo Docker

```
docker compose up --build
```

Frontend em http://localhost:5173 e documentação da API em http://localhost:8000/docs.

### Opção 2: desenvolvimento local

```
docker compose up -d db

cd backend
cp .env.example .env
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

Em outro terminal:

```
cd frontend
cp .env.example .env
npm install
npm run dev
```

Testes do backend: `cd backend && uv run pytest`

## Uso de Inteligência Artificial

### Ferramenta utilizada
Claude Design

### Prompt utilizado
#### Criação de protótipo web — FiadoFácil

Quero que você desenvolva um protótipo visual completo de um sistema web chamado **FiadoFácil**, utilizando como referência principal a imagem anexada nesta conversa.

Leia atentamente todas as instruções antes de começar. O objetivo é criar uma interface moderna, organizada, intuitiva e visualmente semelhante à referência apresentada.

#### 1. Sobre o projeto

O FiadoFácil é um sistema de gerenciamento de vendas fiadas voltado principalmente para pequenos comerciantes e donos de estabelecimentos comerciais.

O sistema tem como finalidade facilitar o controle de clientes, compras realizadas a prazo, valores devedores e pagamentos recebidos, substituindo anotações manuais e proporcionando uma melhor organização financeira para o comerciante.

A interface deve ser simples e fácil de utilizar, inclusive por pessoas com pouca familiaridade com tecnologia.

#### 2. Identidade visual

Utilize a imagem anexada como referência visual obrigatória.

Mantenha uma identidade visual próxima à apresentada, seguindo estas características:

- Verde-escuro como cor principal da identidade visual.
- Verde-claro para botões, destaques e elementos positivos.
- Fundo branco ou cinza muito claro.
- Tipografia moderna, legível e com boa hierarquia visual.
- Menu lateral fixo com ícones e opções de navegação.
- Cards com cantos arredondados e sombras discretas.
- Tabelas organizadas e formulários simples.
- Interface limpa, profissional e sem excesso de elementos.

O nome FiadoFácil deve aparecer na identidade visual, acompanhado de um ícone de carrinho de compras, semelhante ao da referência.

Não crie uma identidade visual completamente diferente. A intenção é preservar o estilo da imagem enviada, aprimorando a qualidade e a consistência visual quando necessário.

#### 3. Telas obrigatórias

Desenvolva as seguintes telas:

#### Tela 1 — Login

Crie uma tela de autenticação contendo:
- Logo FiadoFácil.
- Campo de e-mail ou usuário.
- Campo de senha.
- Botão para entrar.
- Opção para visualizar a senha.
- Link para recuperação de senha.

A tela deve seguir a identidade visual do restante do sistema.

#### Tela 2 — Página inicial (Dashboard)

Crie um painel administrativo contendo:

- Saudação ao usuário.
- Card com o valor total a receber.
- Card com quantidade de clientes cadastrados.
- Card com quantidade de compras fiadas.
- Seção de últimos registros realizados.
- Atalho para cadastrar cliente.
- Atalho para registrar novo fiado.

Os indicadores devem apresentar valores fictícios coerentes para fins de demonstração.

#### Tela 3 — Listagem de clientes

Crie uma página de gerenciamento de clientes contendo:

- Título "Clientes".
- Botão "Novo Cliente".
- Campo de pesquisa por nome.
- Tabela com nome, telefone, saldo devedor e ações.
- Botão para visualizar os detalhes de cada cliente.
- Botão para editar os dados do cliente.

Utilize alguns clientes fictícios para preencher a tabela.

#### Tela 4 — Detalhamento do cliente

Crie uma página individual para visualizar as informações de determinado cliente.

Ela deve apresentar:
- Nome do cliente.
- Número de telefone.
- Saldo devedor atual.
- Histórico de compras fiadas.
- Histórico de pagamentos recebidos.
- Datas e valores das movimentações.

O saldo devedor deve receber destaque visual.

#### Tela 5 — Cadastro de cliente

Crie um formulário para cadastrar novos clientes, contendo:

- Nome completo.
- Telefone.
- CPF (opcional).
- Endereço (opcional).
- Botão para salvar.
- Botão para cancelar.

Após salvar, apresente uma mensagem visual de confirmação.

#### Tela 6 — Registrar fiado

Crie um formulário para registrar uma nova compra fiada, contendo:

- Seleção do cliente.
- Campo para informar o produto ou descrição da compra.
- Valor da compra.
- Data da compra.
- Campo de observação opcional.
- Botão para salvar.
- Botão para cancelar.

#### Tela 7 — Registrar pagamento

Crie uma página para registrar pagamentos realizados pelos clientes, contendo:

- Seleção do cliente.
- Valor pago.
- Data do pagamento.
- Botão para salvar pagamento.

Após o registro, apresente uma mensagem de sucesso.

#### 4. Navegação e funcionamento do protótipo

Não quero apenas imagens estáticas das telas. Quero um protótipo navegável, com interações entre as páginas.

Implemente, sempre que possível:

- Navegação entre as opções do menu lateral.
- Abertura dos detalhes de um cliente ao clicar em visualizar.
- Acesso ao formulário de cadastro de clientes.
- Acesso ao formulário de registro de fiado.
- Acesso ao formulário de pagamento.
- Pesquisa de clientes por nome.
- Ações de salvar e cancelar formulários.
- Mensagens visuais de sucesso após operações.
- Navegação de retorno entre as páginas.

Utilize dados fictícios para demonstrar o funcionamento.

Não é necessário desenvolver um backend, banco de dados ou sistema de autenticação real. O objetivo é construir um protótipo de interface com interações demonstrativas.

#### 5. Organização e responsividade

Priorize a visualização em computadores e notebooks, pois o sistema será utilizado principalmente em ambiente desktop.

Mantenha:
- Menu lateral consistente em todas as páginas internas.
- Alinhamento e espaçamento padronizados.
- Botões com aparência consistente.
- Formulários bem distribuídos.
- Tabelas com boa legibilidade.

Também procure adaptar a interface para telas menores, sem comprometer a experiência principal em desktop.

#### 6. Qualidade visual

Quero um resultado com aparência de um sistema real, pronto para ser apresentado em um trabalho acadêmico.

Evite:
- Interfaces genéricas.
- Excesso de cores.
- Elementos desalinhados.
- Textos em inglês.
- Informações desnecessárias.
- Telas com aparência inacabada.
- Componentes com estilos diferentes entre as páginas.

Utilize português brasileiro em todos os textos, botões, títulos e mensagens.

#### 7. Entrega final

Ao finalizar, quero que você:

1. Desenvolva todas as telas solicitadas.
2. Garanta que o protótipo tenha navegação entre as páginas.
3. Confira se todas as telas seguem a mesma identidade visual.
4. Disponibilize o protótipo para visualização e interação.
5. Caso a ferramenta permita, disponibilize um link público ou compartilhável.
6. Garanta que seja possível visualizar individualmente as telas de login, listagem de clientes, detalhamento e cadastro.
7. Oriente como obter capturas de tela de cada página para documentação do projeto.

**Importante:** priorize a fidelidade à imagem de referência anexada. Não simplifique o projeto criando apenas quatro telas. Todas as sete telas descritas fazem parte do protótipo desejado.

O resultado deve transmitir a ideia de um sistema profissional, simples de utilizar e voltado à organização das vendas fiadas de pequenos comerciantes.

### Alterações realizadas após a geração

Após a criação inicial do protótipo, foram realizadas algumas revisões e melhorias:

1. **Padronização visual:** revisão das cores, botões e elementos visuais para manter uma identidade consistente entre as telas.

2. **Organização das informações:** ajustes na disposição dos campos, tabelas e indicadores, buscando facilitar a visualização e a utilização do sistema.

3. **Melhoria da navegação:** revisão das opções de navegação entre as telas, buscando tornar o acesso às funcionalidades mais intuitivo.

### Protótipo
As capturas de tela estão disponíveis em `docs/prototipo/`.
