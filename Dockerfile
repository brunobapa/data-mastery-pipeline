# Use uma imagem base Python otimizada para aplicações
FROM python:3.11-slim

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Copia o arquivo de requisitos e instala as dependências
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código fonte
COPY src /app/src

# Comando padrão para rodar o pipeline
CMD ["python", "src/pipeline/main.py"]
