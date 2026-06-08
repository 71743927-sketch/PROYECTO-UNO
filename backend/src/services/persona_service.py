from fastapi import HTTPException, status
from requests import RequestException

from src.repository.persona_repository import PersonaRepository
from src.schemas.persona_schema import PersonaCreate, PersonaResponse, PersonaUpdate


class PersonaService:
    def __init__(self) -> None:
        self.repository = PersonaRepository()

    def listar(self) -> list[PersonaResponse]:
        try:
            return self.repository.listar()
        except RequestException as exc:
            raise HTTPException(
                status_code=502,
                detail='Error conectando con Firestore REST API',
            ) from exc

    def obtener_por_documento(self, doc_identidad: str) -> PersonaResponse:
        try:
            persona = self.repository.obtener_por_documento(doc_identidad)
        except RequestException as exc:
            raise HTTPException(
                status_code=502,
                detail='Error conectando con Firestore REST API',
            ) from exc

        if persona is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Persona no encontrada',
            )

        return persona

    def crear(self, persona: PersonaCreate) -> PersonaResponse:
        try:
            existente = self.repository.obtener_por_documento(persona.docIdentidad)

            if existente is not None:
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail='Ya existe una persona con ese documento',
                )

            return self.repository.crear(persona)
        except HTTPException:
            raise
        except RequestException as exc:
            raise HTTPException(
                status_code=502,
                detail='Error conectando con Firestore REST API',
            ) from exc

    def actualizar(self, doc_identidad: str, persona: PersonaUpdate) -> PersonaResponse:
        try:
            actualizada = self.repository.actualizar(doc_identidad, persona)
        except RequestException as exc:
            raise HTTPException(
                status_code=502,
                detail='Error conectando con Firestore REST API',
            ) from exc

        if actualizada is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Persona no encontrada',
            )

        return actualizada

    def eliminar(self, doc_identidad: str) -> dict[str, str]:
        try:
            eliminado = self.repository.eliminar(doc_identidad)
        except RequestException as exc:
            raise HTTPException(
                status_code=502,
                detail='Error conectando con Firestore REST API',
            ) from exc

        if not eliminado:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Persona no encontrada',
            )

        return {'message': 'Persona eliminada correctamente'}