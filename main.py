import os
import platform
import socket
import time
from datetime import datetime
from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Portainer Test App")

# Registrar o momento em que a aplicação iniciou
START_TIME = datetime.now()

@app.get("/", response_class=HTMLResponse)
async def get_index():
    try:
        # Lê o arquivo index.html no mesmo diretório
        html_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")
        with open(html_path, "r", encoding="utf-8") as f:
            content = f.read()
        return HTMLResponse(content=content)
    except FileNotFoundError:
        return HTMLResponse(
            content="<h1>Erro: index.html não encontrado no contêiner!</h1>",
            status_code=404
        )

@app.get("/api/info")
async def get_info():
    uptime = datetime.now() - START_TIME
    uptime_str = str(uptime).split(".")[0] # Formato: H:MM:SS
    
    return {
        "hostname": socket.gethostname(),
        "os": f"{platform.system()} {platform.release()}",
        "python_version": platform.python_version(),
        "server_time": datetime.now().strftime("%d/%m/%Y %H:%M:%S"),
        "uptime": uptime_str,
        "environment": os.environ.get("ENV_MODE", "Produção (Docker/Portainer)")
    }

@app.get("/api/ping")
async def ping():
    return {
        "status": "success",
        "timestamp": time.time()
    }

if __name__ == "__main__":
    import uvicorn
    # Inicia o servidor na porta 8000
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
