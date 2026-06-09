# Usar imagem oficial do Python em versão slim (menor tamanho e maior segurança)
FROM python:3.11-slim

# Definir o diretório de trabalho dentro do contêiner
WORKDIR /app

# Instalar dependências necessárias para compilar pacotes se preciso (opcional, slim já vem bem enxuta)
# RUN apt-get update && apt-get install -y --no-install-recommends build-essential && rm -rf /var/lib/apt/lists/*

# Copiar apenas o arquivo de dependências primeiro para aproveitar o cache de camadas do Docker
COPY requirements.txt .

# Instalar dependências do Python
RUN pip install --no-cache-dir -r requirements.txt

# Copiar todo o conteúdo do projeto para o diretório de trabalho
COPY . .

# Expor a porta que o FastAPI vai rodar
EXPOSE 8000

# Variável de ambiente padrão
ENV ENV_MODE="Produção (Docker/Portainer)"

# Comando para rodar a aplicação
CMD ["python", "main.py"]
