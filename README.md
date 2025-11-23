# Reels Docker - Projeto Simples

Projeto Docker simples que abre o navegador, navega para uma URL e tira um screenshot.

## 🚀 Como usar

### Build da imagem

```bash
# Windows (PowerShell)
docker build -t reels-docker .

# Linux/Mac
docker build -t reels-docker .
```

### Executar o container

```bash
# Windows (PowerShell)
docker run --rm -v ${PWD}/outputs:/app/outputs reels-docker

# Linux/Mac
docker run --rm -v $(pwd)/outputs:/app/outputs reels-docker
```

## ⚙️ Configuração

Você pode configurar via variáveis de ambiente:

- `TARGET_URL`: URL para visitar (padrão: https://www.instagram.com)
- `HEADLESS`: Executar em modo headless (padrão: true)

### Exemplo com variáveis customizadas:

```bash
# Windows (PowerShell)
docker run --rm `
  -e TARGET_URL=https://www.google.com `
  -e HEADLESS=false `
  -v ${PWD}/outputs:/app/outputs `
  reels-docker

# Linux/Mac
docker run --rm \
  -e TARGET_URL=https://www.google.com \
  -e HEADLESS=false \
  -v $(pwd)/outputs:/app/outputs \
  reels-docker
```

## 📁 Estrutura

```
reels-docker/
├── main.py              # Código principal
├── requirements.txt     # Dependências Python
├── Dockerfile          # Configuração Docker
├── README.md           # Este arquivo
└── outputs/            # Pasta onde os screenshots são salvos
```

## 📸 Screenshots

Os screenshots são salvos em `outputs/screenshot.png` (quando montado o volume) ou dentro do container em `/app/screenshot.png`.

## 🛠️ Desenvolvimento Local

Se quiser testar localmente sem Docker:

```bash
# Instala dependências
pip install -r requirements.txt

# Instala navegadores do Playwright
playwright install chromium

# Executa
python main.py
```

## 📝 Notas

- Por padrão, roda em modo headless (sem interface gráfica)
- Para ver o navegador rodando, configure `HEADLESS=false` (requer configuração X11 no Docker)
- O projeto é bem simples, apenas um "Hello World" para demonstrar o conceito

