import requests

from src.database import get_collection_url, get_document_url
from src.schemas.persona_schema import PersonaCreate, PersonaResponse, PersonaUpdate


def to_firestore_fields(data: dict) -> dict:
    fields = {}

    for key, value in data.items():
        if isinstance(value, int):
            fields[key] = {'integerValue': str(value)}
        elif isinstance(value, float):
            fields[key] = {'doubleValue': value}
        elif isinstance(value, bool):
            fields[key] = {'booleanValue': value}
        elif value is None:
            fields[key] = {'nullValue': None}
        else:
            fields[key] = {'stringValue': str(value)}

    return {'fields': fields}


def from_firestore_document(document: dict) -> dict:
    raw_fields = document.get('fields', {})
    data = {}

    for key, value in raw_fields.items():
        if 'stringValue' in value:
            data[key] = value['stringValue']
        elif 'integerValue' in value:
            data[key] = int(value['integerValue'])
        elif 'doubleValue' in value:
            data[key] = float(value['doubleValue'])
        elif 'booleanValue' in value:
            data[key] = bool(value['booleanValue'])
        elif 'nullValue' in value:
            data[key] = None

    return data


class PersonaRepository:
    def listar(self) -> list[PersonaResponse]:
        response = requests.get(get_collection_url(), timeout=20)

        if response.status_code == 404:
            return []

        response.raise_for_status()

        documents = response.json().get('documents', [])
        personas = [
            PersonaResponse(**from_firestore_document(document))
            for document in documents
        ]

        return sorted(personas, key=lambda persona: persona.nombre.lower())

    def obtener_por_documento(self, doc_identidad: str) -> PersonaResponse | None:
        response = requests.get(get_document_url(doc_identidad), timeout=20)

        if response.status_code == 404:
            return None

        response.raise_for_status()

        return PersonaResponse(**from_firestore_document(response.json()))

    def crear(self, persona: PersonaCreate) -> PersonaResponse:
        data = persona.model_dump()

        response = requests.patch(
            get_document_url(persona.docIdentidad),
            json=to_firestore_fields(data),
            timeout=20,
        )

        response.raise_for_status()

        return PersonaResponse(**from_firestore_document(response.json()))

    def actualizar(self, doc_identidad: str, persona: PersonaUpdate) -> PersonaResponse | None:
        existente = self.obtener_por_documento(doc_identidad)

        if existente is None:
            return None

        data = existente.model_dump()
        data.update(persona.model_dump(exclude_unset=True))

        response = requests.patch(
            get_document_url(doc_identidad),
            json=to_firestore_fields(data),
            timeout=20,
        )

        response.raise_for_status()

        return PersonaResponse(**from_firestore_document(response.json()))

    def eliminar(self, doc_identidad: str) -> bool:
        existente = self.obtener_por_documento(doc_identidad)

        if existente is None:
            return False

        response = requests.delete(get_document_url(doc_identidad), timeout=20)
        response.raise_for_status()

        return True