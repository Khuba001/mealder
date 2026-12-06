from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles

app = FastAPI()

templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")


meal = [{"id":1, "name":'chicken', "options":['Pan seared','Roast','Grill','Fry']},{"id":2,"name":'starch', "options":['Mashed potatoes','rice','bread','pasta']},{"id":1, "name":'vegetables', "options":['salad','Roasted','coleslaw','fermented']},{"id":1, "name":'sauce', "options":['Pan sauce','tomato','curry','mayo based']}]

@app.get('/')
def root(request: Request):
    return templates.TemplateResponse(request,"home.html",{'meals':meal})
