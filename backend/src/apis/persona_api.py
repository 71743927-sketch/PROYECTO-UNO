from fastapi import APIRouter, status

from src.schemas.persona_schema import PersonaCreate, PersonaResponse, PersonaUpdate
from src.services.persona_service import PersonaService

router = APIRouter(prefix='/personas', tags=['Personas'])

persona_service = PersonaService()


@router.get('/', response_model=list[PersonaResponse])
def listar_personas() -> list[PersonaResponse]:
    return persona_service.listar()


@router.get('/{doc_identidad}', response_model=PersonaResponse)
def obtener_persona(doc_identidad: str) -> PersonaResponse:
    return persona_service.obtener_por_documento(doc_identidad)


@router.post('/', response_model=PersonaResponse, status_code=status.HTTP_201_CREATED)
def crear_persona(persona: PersonaCreate) -> PersonaResponse:
    return persona_service.crear(persona)


@router.put('/{doc_identidad}', response_model=PersonaResponse)
def actualizar_persona(doc_identidad: str, persona: PersonaUpdate) -> PersonaResponse:
    return persona_service.actualizar(doc_identidad, persona)


@router.delete('/{doc_identidad}')
def eliminar_persona(doc_identidad: str) -> dict[str, str]:
    return persona_service.eliminar(doc_identidad)