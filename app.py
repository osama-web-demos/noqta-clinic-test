from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI(title="Noqta Clinic Test")

@app.get("/", response_class=HTMLResponse)
def 
