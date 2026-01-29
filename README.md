# 🚀 Data Mastery Pipeline: Engenharia de Dados de Elite

Este repositório serve como um **projeto de referência** para demonstrar a aplicação de **boas práticas de Engenharia de Software** em um pipeline de dados.

O objetivo principal é ir além da simples extração e transformação, focando na **qualidade, confiabilidade e automação** do código, que são os fatores que realmente chamam a atenção de recrutadores exigentes.

## ✨ Destaques de Engenharia de Software

| Prática | Implementação | Benefício para o Recrutador |
| :--- | :--- | :--- |
| **Testes Unitários** | Utilização do `pytest` para garantir que a lógica de extração e transformação funcione conforme o esperado. | Demonstra preocupação com a **confiabilidade** do código e a cultura de **engenharia de qualidade**. |
| **Logging Profissional** | Uso da biblioteca `logging` do Python com níveis de severidade (INFO, WARNING, ERROR) em vez de `print()`. | Evidencia a capacidade de gerenciar logs em **ambientes de produção** e facilitar a **observabilidade** do pipeline. |
| **Conteinerização** | `Dockerfile` para empacotar a aplicação e suas dependências. | Mostra familiaridade com **implantação e portabilidade** (Docker, Kubernetes), essencial para a infraestrutura moderna de dados. |
| **Integração Contínua (CI)** | Configuração do **GitHub Actions** para rodar testes e *linters* automaticamente a cada *push*. | Prova que o código é sempre **testado e validado** antes de ser integrado, seguindo o padrão de **DevOps para Dados**. |

## 🛠️ Tecnologias

*   **Linguagem:** Python 3.11+
*   **Bibliotecas:** `yfinance`, `pandas`
*   **Testes:** `pytest`
*   **Conteinerização:** Docker
*   **CI/CD:** GitHub Actions

## ⚙️ Como Executar

### 1. Localmente (Python)

1.  Clone o repositório.
2.  Crie um ambiente virtual e instale as dependências: `pip install -r requirements.txt`
3.  Execute o pipeline: `python src/pipeline/main.py`

### 2. Com Docker

1.  Construa a imagem: `docker build -t data-mastery-pipeline .`
2.  Execute o container: `docker run data-mastery-pipeline`

### 3. Rodando os Testes

Execute o `pytest` na raiz do projeto:

\`\`\`bash
pytest
\`\`\`

## 📂 Estrutura do Projeto

\`\`\`
.
├── Dockerfile
├── README.md
├── requirements.txt
├── src/
│   └── pipeline/
│       └── main.py  # Código do pipeline com Logging
└── tests/
    └── test_pipeline.py # Testes unitários com pytest
\`\`\`
