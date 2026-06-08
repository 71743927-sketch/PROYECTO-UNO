from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.apis.persona_api import router as persona_router

app = FastAPI(
    title='EJERCICIO_UNO API',
    description='FastAPI + Firestore REST API',
    version='1.0.0',
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=False,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(persona_router, prefix='/api')


@app.get('/')
def root() -> dict[str, str]:
    return {'message': 'Backend FastAPI con Firestore REST API funcionando'}


@app.get('/health')
def health() -> dict[str, str]:
    return {'status': 'ok'}