# Dockerfile para Reels Docker - Projeto Simples
FROM ubuntu:22.04

# Evita prompts interativos
ENV DEBIAN_FRONTEND=noninteractive

# Define o diretório de trabalho
WORKDIR /app

# Instala Python e dependências do sistema
RUN apt-get update && apt-get install -y \
    python3 \
    python3-pip \
    wget \
    ca-certificates \
    fonts-liberation \
    libasound2 \
    libatk-bridge2.0-0 \
    libatk1.0-0 \
    libatspi2.0-0 \
    libcups2 \
    libdbus-1-3 \
    libdrm2 \
    libgbm1 \
    libgtk-3-0 \
    libnspr4 \
    libnss3 \
    libwayland-client0 \
    libxcomposite1 \
    libxdamage1 \
    libxfixes3 \
    libxkbcommon0 \
    libxrandr2 \
    xdg-utils \
    && rm -rf /var/lib/apt/lists/*

# Copia os arquivos de requisitos
COPY requirements.txt .

# Instala as dependências Python
RUN pip3 install --no-cache-dir -r requirements.txt

# Instala o Chromium do Playwright
RUN playwright install chromium

# Copia o código da aplicação
COPY main.py .

# Cria diretório para screenshots
RUN mkdir -p /app/outputs

# Define variáveis de ambiente padrão
ENV TARGET_URL=https://www.instagram.com
ENV HEADLESS=true
ENV PYTHONUNBUFFERED=1

# Comando padrão
CMD ["python3", "main.py"]
