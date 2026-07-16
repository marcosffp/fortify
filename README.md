<img width="1600" style="height:auto; border-radius: 12px;" alt="banner" src="image/banner.png" />

# Fortifyy

> Laboratório educacional prático que mostra, com APIs HTTP reais, como 14 vulnerabilidades web comuns funcionam e como cada uma é corrigida — dispare o mesmo ataque (curl, `requests`, Postman) contra um servidor vulnerável e um servidor seguro e veja a diferença de comportamento acontecer de verdade.

---

## Stack

![Python](https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3-000000?style=for-the-badge&logo=flask&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-8-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-in--memory-07405E?style=for-the-badge&logo=sqlite&logoColor=white)

---

## Sumário

- [Sobre o projeto](#sobre-o-projeto)
- [Arquitetura](#arquitetura)
- [Funcionalidades](#funcionalidades)
- [Stack em detalhe](#stack-em-detalhe)
- [Estrutura do repositório](#estrutura-do-repositório)
- [Documentação completa](#documentação-completa)
- [Como executar](#como-executar)
- [Testes](#testes)

---

## Sobre o projeto

Vulnerabilidades de segurança web são fáceis de descrever em texto e difíceis de sentir na pele sem montar um laboratório de verdade. O Fortifyy resolve isso subindo, para cada vulnerabilidade, um servidor HTTP **vulnerável** e um servidor HTTP **seguro** que implementam a mesma regra de negócio — o mesmo ataque disparado contra os dois produz resultados diferentes: dado vazado de outra pessoa, query manipulada, sessão sequestrada... contra um recusa educada do outro.

O conteúdo das 14 vulnerabilidades (regra de negócio, por que existem, como cada versão se comporta) vem de `vulnerabilities/*.md`, documentos extraídos de um projeto de referência (SecureVault) e usados aqui **apenas como especificação de conteúdo** — o Fortifyy não depende do código, backend ou stack daquele projeto; cada servidor é reconstruído do zero em Python/Flask.

Cada cenário segue a mesma estrutura pedagógica: o que a regra garante → por que a falha é perigosa → um `app_vulnerable.py` onde o ataque funciona de verdade contra uma API real → um `app_secure.py` onde o mesmo ataque é bloqueado → testes automatizados provando os dois comportamentos.

## Arquitetura

```mermaid
flowchart LR
    Attacker["Atacante<br/>(curl / requests / Postman)"]

    subgraph Vuln["app_vulnerable.py — porta N0"]
        VulnRoute["Rota Flask<br/>(vulnerável)"]
    end

    subgraph Secure["app_secure.py — porta N1"]
        SecureRoute["Rota Flask<br/>(segura)"]
    end

    Data["Dados em memória<br/>(dict/list ou SQLite :memory:)"]

    Attacker -->|"mesmo payload"| VulnRoute
    Attacker -->|"mesmo payload"| SecureRoute
    VulnRoute --> Data
    SecureRoute --> Data
    VulnRoute -->|"resposta: dado vazado"| Attacker
    SecureRoute -->|"resposta: bloqueado"| Attacker
```

Não há frontend. Cada vulnerabilidade é um par de aplicações Flask independentes, cada uma na sua porta, expondo a mesma rota e o mesmo contrato de request/response — a única diferença de código entre as duas é a linha (ou linhas) que decide se o dado é validado/escopado/sanitizado antes de responder. Ambas leem e escrevem sobre a mesma fonte de dados em memória (`lab/common/mock_data.py`), garantindo que a comparação seja justa.

## Funcionalidades

| Área | O que o sistema faz |
|---|---|
| Par de servidores por vulnerabilidade | `app_vulnerable.py` e `app_secure.py` expõem a mesma rota HTTP, atacável de verdade |
| Exploração manual | Cada cenário documenta um exemplo de `curl`/`requests` para disparar o ataque e comparar as respostas |
| Testes automatizados | `pytest` cobre o ataque bem-sucedido no vulnerável, o mesmo ataque bloqueado no seguro, e um caso benigno |
| Conteúdo pedagógico | Regra de negócio, por que existe e o "cenário que não pode acontecer", extraídos de `vulnerabilities/*.md` |

## Stack em detalhe

### Backend
- **Python 3.11+** — linguagem do laboratório inteiro
- **Flask** — servidor HTTP mínimo por vulnerabilidade, uma app por variante (vulnerável/segura)
- **SQLite em memória** (`sqlite3`, `:memory:`) — usado só nas vulnerabilidades que exigem uma consulta SQL real (ex: SQL Injection)
- **PyJWT** — usado nas vulnerabilidades de token (JWT alg confusion, revogação de JWT)

### Testes
- **pytest** — suíte de testes de cada cenário
- **Flask `test_client()`** — dispara requisições HTTP reais dentro do teste, sem precisar subir um processo separado
- **requests** — usado nos exemplos de exploração manual, contra o servidor rodando de verdade (`python app_vulnerable.py`)

## Estrutura do repositório

```
fortifyy/
├── lab/
│   ├── main.py                # Menu interativo: escolhe a vulnerabilidade e sobe/derruba os servidores
│   ├── common/               # Dados mockados e utilidades reutilizadas entre vulnerabilidades
│   └── 01-idor/               # Um módulo por vulnerabilidade (app_vulnerable.py + app_secure.py + testes)
├── vulnerabilities/          # Conteúdo fonte (regra de negócio) de cada vulnerabilidade — não é código
├── docs/plans/                # Planos de feature e roteiro de implementação
├── Dockerfile                 # Roda o menu interativo sem precisar instalar Python
├── requirements.txt
└── .claude/skills/            # Skills do Claude Code usadas para manter o projeto
```

## Documentação completa

A documentação técnica detalhada vive em [`docs/`](docs/plans/).

| Documento | Conteúdo |
|---|---|
| [Roteiro de implementação](docs/plans/roteiro-implementacao.md) | Fases de construção do laboratório e das 14 vulnerabilidades |

## Como executar

O jeito mais fácil de explorar o laboratório é o menu interativo (`lab/main.py`): ele lista as 14 vulnerabilidades, mostra a regra de negócio e um exemplo de `curl` para a que você escolher, e sobe/derruba os servidores vulnerável e seguro para você — sem precisar decorar portas ou abrir múltiplos terminais manualmente.

### Opção 1 — com Python instalado

**Pré-requisitos:** Python 3.11+

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python lab/main.py
```

### Opção 2 — só com Docker (sem precisar instalar Python)

**Pré-requisitos:** Docker

```bash
docker build -t fortifyy .
docker run --rm -it -p 5010-5141:5010-5141 fortifyy
```

O `-p 5010-5141:5010-5141` publica de uma vez todas as portas usadas pelas 14 vulnerabilidades, para que o `curl`/`requests` do seu terminal alcance qualquer par de servidores que você escolher no menu.

### Navegação no menu

- Escolha o número da vulnerabilidade para ver a regra de negócio e o exemplo de ataque
- Escolha rodar o servidor vulnerável, o seguro, ou os dois ao mesmo tempo
- `ENTER` a qualquer momento derruba o(s) servidor(es) e volta para o menu anterior — `0` volta/sai em qualquer tela

### Rodando um cenário manualmente (sem o menu)

```bash
# a partir da raiz do repositório, com o venv ativado
PYTHONPATH=. python lab/01-idor/app_vulnerable.py   # em um terminal
PYTHONPATH=. python lab/01-idor/app_secure.py       # em outro terminal
```

Cada `app_vulnerable.py`/`app_secure.py` imprime a porta em que está escutando ao subir — dispare o mesmo `curl`/`requests` contra as duas e compare as respostas.

## Testes

```bash
pytest
```
