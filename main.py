from typing import Annotated
from uuid import uuid4
from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

clients = []


templates = Jinja2Templates(directory="templates")

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse) 
def root(request: Request):
    return templates.TemplateResponse(
        "index.html",  
        {
            "request": request, 
            "clients_list": clients
            } 
    )


@app.get("/clients/delete", response_class=RedirectResponse)
def delete_client(client_id: str):
    global clients
    clients = [c for c in clients if str(c["id"]) != client_id]
    return RedirectResponse("/", status_code=303)




@app.post("/clients/add", response_class=RedirectResponse)
def create_client(client_name: Annotated[str, Form()]):
    new_client = {
        "id": uuid4(),
        "name": client_name
    }
    clients.append(new_client)
    return RedirectResponse("/", status_code=303)