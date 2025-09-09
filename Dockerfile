#etapa runtime (rápida para dev)

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \ PYTHONUNBUFFERED=1 \ PIP_NO_CACHE_DIR=1

# Definir o diretório de trabalho no container

WORKDIR /app

#opcional - atualizar o pip

RUN python -m pip install --upgrade pip

#instalar as dependencias

COPY requirements.txt .

RUN pip install -r requirements.txt

#copiar o app por ultimo para aproveitar o cache

COPY app ./app

# PADRAO -  Expor a porta em que a aplicação vai rodar, ELE DOCUMENTA A PORTA USADA PELA APLICACAO DENTRO DO CONTAINER
#NÃO É PUBLICACAO DE PORTA NO HOST. QUEM VAI PUBLICAR É O DOCKER RUN -P/COMPOSE
#METADADO

EXPOSE 8000

# Comando para rodar a aplicação FastAPI com Uvicorn

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

