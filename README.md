# Projeto Testes — Automação de API e Web

Automação de testes cobrindo a API Petstore e o sistema web SauceDemo, com pipeline CI/CD via GitHub Actions.

---

## Tecnologias

| Camada | Tecnologia |
|--------|-----------|
| Linguagem | Python 3.12 |
| Testes | pytest |
| API | requests |
| Web | Selenium 4 |
| Relatórios | pytest-html |
| CI | GitHub Actions |

---

## Estrutura do Projeto

```
projeto-testes/
├── api-tests/              # Automação de API (Petstore)
│   ├── tests/
│   │   ├── test_pet.py
│   │   ├── test_store.py
│   │   └── test_user.py
│   ├── utils/
│   │   └── api_client.py   # Cliente HTTP reutilizável
│   ├── pytest.ini
│   └── requirements.txt
├── web-tests/              # Automação Web (SauceDemo)
│   ├── pages/              # Page Objects
│   │   ├── login_page.py
│   │   ├── inventory_page.py
│   │   └── checkout_page.py
│   ├── tests/
│   │   └── test_e2e.py
│   ├── pytest.ini
│   └── requirements.txt
├── .github/
│   └── workflows/
│       └── ci.yml          # Pipeline CI/CD
├── .python-version         # Versão Python usada no projeto
└── README.md
```

---

## Pré-requisitos

- Python 3.12
- Google Chrome instalado para os testes web locais

### Ambiente virtual

Execute na raiz do repositório:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Se usar `pyenv`, o arquivo `.python-version` já aponta para Python 3.12.

---

## Automação de API — Petstore

**Swagger:** `https://petstore.swagger.io/`  
**Base URL da API:** `https://petstore.swagger.io/v2`

### Cenários cobertos

| Módulo | Cenários |
|--------|----------|
| **Pet** | Criar, consultar, atualizar, buscar por status e deletar pet |
| **Store** | Consultar inventário, criar pedido, consultar pedido e deletar pedido |
| **User** | Criar usuário, login, consultar, atualizar, logout e deletar |

### Instalação e execução

```bash
cd api-tests
source ../.venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

O relatório HTML é gerado em `api-tests/report.html`.

---

## Automação Web — SauceDemo

**URL:** `https://www.saucedemo.com/`

### Fluxo E2E

1. Login com usuário válido
2. Adição de produtos ao carrinho
3. Verificação do carrinho
4. Preenchimento de dados de entrega
5. Confirmação do pedido

### Design Pattern

Utiliza o padrão **Page Object Model (POM)**: cada página da aplicação é representada por uma classe dedicada, separando a lógica de localização de elementos da lógica de teste.

### Instalação e execução

> Requer Google Chrome instalado.

```bash
cd web-tests
source ../.venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest
```

O relatório HTML é gerado em `web-tests/report.html`.

Para assistir o navegador localmente:

```bash
cd web-tests
source ../.venv/bin/activate
HEADLESS=false python -m pytest
```

---

## CI/CD — GitHub Actions

A pipeline é executada automaticamente em todo `push` e `pull request`, rodando os dois projetos em paralelo.

```
.github/workflows/ci.yml
├── Job: api-tests   → instala deps e executa pytest no api-tests/
└── Job: web-tests   → instala Chrome, deps e executa pytest no web-tests/
```

Os relatórios HTML ficam disponíveis como artefatos na aba **Actions** do repositório.

---

## Evidências para apresentação

Após executar os testes, usar como prints:

- Terminal com `python -m pytest` em `api-tests/`
- Terminal com `python -m pytest` em `web-tests/`
- Relatórios `api-tests/report.html` e `web-tests/report.html`
- Execução da pipeline na aba **Actions** do GitHub

---

## Roteiro rápido de apresentação

1. Mostrar a organização em dois projetos dentro do mesmo repositório.
2. Explicar o cliente HTTP reutilizável da Petstore.
3. Demonstrar o padrão Page Object no SauceDemo.
4. Rodar os testes ou abrir os relatórios HTML.
5. Mostrar a pipeline executando API e Web automaticamente.

