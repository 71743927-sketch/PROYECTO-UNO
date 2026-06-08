import os
from urllib.parse import quote

from dotenv import load_dotenv

load_dotenv()

FIREBASE_PROJECT_ID = os.getenv('FIREBASE_PROJECT_ID', '')
FIRESTORE_COLLECTION = os.getenv('FIRESTORE_COLLECTION', 'personas')


def get_firestore_base_url() -> str:
    if not FIREBASE_PROJECT_ID:
        raise RuntimeError('Falta FIREBASE_PROJECT_ID')

    return (
        'https://firestore.googleapis.com/v1/projects/'
        + FIREBASE_PROJECT_ID
        + '/databases/(default)/documents'
    )


def get_collection_url() -> str:
    return get_firestore_base_url() + '/' + FIRESTORE_COLLECTION


def get_document_url(doc_id: str) -> str:
    return get_firestore_base_url() + '/' + FIRESTORE_COLLECTION + '/' + quote(doc_id, safe='')