FROM python:3.12-slim

# Define o diretório de trabalho
WORKDIR /app

# Impede que o Python gere arquivos .pyc e permite logs em tempo real
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Instala dependências do sistema (se necessário para o Django + Postgres)
RUN apt-get update && apt-get install -y libpq-dev gcc netcat-openbsd


# Copia primeiro apenas o arquivo de requisitos (melhora o cache do Docker)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./entrypoint.sh .
RUN sed -i 's/\r$//' entrypoint.sh
RUN chmod +x entrypoint.sh

# Copia o restante do código do projeto para dentro de /app
COPY . .

ENTRYPOINT ["/app/entrypoint.sh"]