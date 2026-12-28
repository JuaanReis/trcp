from provider.conf import config
import sqlite3
import httpx
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from .routes import router

config = config["api"]
app = FastAPI(title="TRCP API", version=config["version"])
app.include_router(router)

@app.exception_handler(ValueError)
async def invalid_input(request: Request, exc: ValueError):
    return JSONResponse(status_code=400, content={"detail": str(exc)})

@app.exception_handler(httpx.RequestError)
@app.exception_handler(RuntimeError)
async def upstream_error(request: Request, exc: Exception):
    return JSONResponse(status_code=502, content={"detail": str(exc)})

@app.exception_handler(sqlite3.Error)
async def database_error(request: Request, exc: sqlite3.Error):
    return JSONResponse(status_code=500, content={"detail": "Erro no banco de dados"})

def main():
    import uvicorn
    uvicorn.run(app, host=config["host"], port=config["port"])

if __name__ == "__main__":
    main()
