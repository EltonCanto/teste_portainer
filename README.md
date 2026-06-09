# Projeto de Teste: Docker + Portainer (Deploy via Git)

Este é um projeto simples e moderno em Python com **FastAPI** desenvolvido para testar o fluxo de deploy automatizado via Git no **Portainer** e acessá-lo através do navegador do seu computador Windows 10.

O aplicativo exibe um painel (dashboard) com tema escuro e glassmorphism contendo informações internas do contêiner e um teste interativo de latência.

---

## 🛠️ Tecnologias Utilizadas

- **FastAPI** (Python 3.11)
- **HTML5 & CSS3** (Customizado, Responsivo, Tema Escuro)
- **Docker & Docker Compose**

---

## 🚀 Como Colocar para Rodar

### Passo 1: Enviar o Projeto para o GitHub

1. No seu computador Windows 10, abra o terminal (PowerShell ou CMD) na pasta deste projeto:
   ```bash
   cd d:\ELTON_ARQUIVOS\Programas-Python\teste_portainer
   ```
2. Inicialize o repositório Git local:
   ```bash
   git init
   ```
3. Crie um repositório vazio no seu **GitHub** (pode ser público ou privado).
4. Associe o repositório local ao GitHub e envie os arquivos:
   ```bash
   git add .
   git commit -m "feat: setup inicial do projeto de teste"
   git branch -M main
   git remote add origin https://github.com/SEU_USUARIO/NOME_DO_REPOSITORIO.git
   git push -u origin main
   ```
   *(Substitua `SEU_USUARIO` e `NOME_DO_REPOSITORIO` pelos dados reais do repositório que você criou).*

---

### Passo 2: Criar a Stack no Portainer (via Git)

1. Acesse o painel do **Portainer** da sua VPS no navegador.
2. No menu lateral esquerdo, sob a seção do seu ambiente (ex: *local*), clique em **Stacks**.
3. Clique no botão **+ Add stack** no canto superior direito.
4. Preencha os campos da seguinte forma:
   - **Name**: `teste-portainer`
   - **Build method**: Selecione **Repository** (isso diz ao Portainer para baixar do Git).
5. Na seção **Repository details**:
   - **Repository URL**: A URL do seu repositório (ex: `https://github.com/seu-usuario/seu-repositorio.git`).
   - **Repository reference**: `refs/heads/main` (ou deixe em branco para a branch padrão).
   - **Compose path**: `docker-compose.yml` (já vem preenchido por padrão).
   - **Authentication**: Se o seu repositório for **privado**, ative essa opção e insira:
     - **Username**: Seu usuário do GitHub.
     - **Personal Access Token**: Um token criado no seu GitHub (Vá em GitHub > Settings > Developer Settings > Personal Access Tokens > Tokens Classic. Crie um com permissão de leitura de repositórios).
6. Role até o final da página e clique no botão **Deploy the stack**.
   - *O Portainer vai clonar o repositório, baixar a imagem base do Python, compilar o Dockerfile e iniciar o serviço automaticamente.*

---

### Passo 3: Acessar a Aplicação no Windows 10

1. Descubra o **IP Público** da sua VPS.
2. No navegador do seu Windows 10, digite o seguinte endereço:
   ```text
   http://IP_DA_SUA_VPS:8000
   ```
3. O painel interativo da aplicação deve carregar na tela.
4. Clique no botão **Testar Conexão** para medir o tempo de resposta (ping/latência) entre o seu navegador e a VPS.

---

## ⚠️ Resolução de Problemas (Troubleshooting)

### A página não carrega (Tempo limite esgotado)
Se o navegador ficar carregando infinitamente e der erro de conexão, o firewall da sua VPS provavelmente está bloqueando a porta `8000`.
- Conecte-se na sua VPS via SSH e libere a porta:
  ```bash
  # Se usar UFW (Ubuntu/Debian)
  sudo ufw allow 8000/tcp
  sudo ufw reload
  
  # Se usar firewalld (CentOS/AlmaLinux)
  sudo firewall-cmd --permanent --add-port=8000/tcp
  sudo firewall-cmd --reload
  ```

### Erro no deploy da Stack no Portainer
Se o Portainer apresentar um erro vermelho ao tentar implantar:
- Verifique se a porta `8000` já não está sendo usada por outro serviço na sua VPS. Se estiver, altere a porta no arquivo `docker-compose.yml` de `"8000:8000"` para outra como `"8080:8000"` e faça um novo commit e push.
- Verifique os logs da Stack clicando no nome dela no Portainer, indo em **Containers** e clicando no ícone de linhas (logs) ao lado do container `teste_portainer_app`.
