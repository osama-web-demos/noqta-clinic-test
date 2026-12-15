from fastapi import FastAPI
from fastapi.responses import HTMLResponse
app = FastAPI()

@app.get("/")
def home():
      return HTMLResponse("<h1 dir=rtl>نظام العيادات شغال</h1>")

@app.get("/health")
def health():
      return {"ok": True}
