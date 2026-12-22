#Debemos traer la libreria de Fast Api
from fastapi import FastAPI
#Creamos una varible para la aplicación.
app = FastAPI()
#Si queremos recibir peticiones, necesitamos metodos con Endpoints
@app.get("/navidad")
def metodoNavidad():
    #Acciones y bucles
    return "Feliz Navidad!!! jojojojoj" 

