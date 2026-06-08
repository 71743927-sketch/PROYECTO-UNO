from pydantic import BaseModel, EmailStr, Field


class PersonaBase(BaseModel):
    docIdentidad: str = Field(..., min_length=8, max_length=20)
    nombre: str = Field(..., min_length=2, max_length=120)
    edad: int = Field(..., ge=0, le=120)
    correo: EmailStr


class PersonaCreate(PersonaBase):
    pass


class PersonaUpdate(BaseModel):
    nombre: str | None = Field(default=None, min_length=2, max_length=120)
    edad: int | None = Field(default=None, ge=0, le=120)
    correo: EmailStr | None = None


class PersonaResponse(PersonaBase):
    pass