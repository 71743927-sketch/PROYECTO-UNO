# AGENTS.md - Backend FastAPI

You are an expert in Python, FastAPI, SQL Server, and scalable web application development.
You write functional, maintainable, performant, and accessible code.

---

## Arquitectura y estructura

- Todas las carpetas y archivos deben crearse dentro de la carpeta src.
- Enrutadores (apis/): En esta carpeta se guardaran todos los endpoints.
- Servicios (services/): Los servicios deben guardarse en esta carpeta. Los servicios son la logica del negocio.
- Repositorio (repository/): Los repositorios deben guardarse en esta carpeta.
- Esquemas (schemas/): En esta carpeta deben guardarse los esquemas para validacion de datos.
- El flujo debe ser: main -> enrutadores -> servicios -> repositorio.

## Base de datos

- La base de datos que se utilizara es SQL Server.
- No se debe hacer uso de ORM.
- La tabla se llama Persona.
- Campos: docIdentidad, nombre, edad, correo.

## Reglas

- Usar FastAPI con APIRouter.
- Usar Pydantic para requests y responses.
- Usar SQL parametrizado.
- No concatenar datos del usuario dentro de SQL.
- No colocar logica de negocio en endpoints.
- No colocar SQL dentro de servicios.
- Centralizar la conexion en database.py.
- Responder en espanol cuando el usuario escriba en espanol.
