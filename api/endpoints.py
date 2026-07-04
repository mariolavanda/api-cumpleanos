from fastapi import APIRouter, HTTPException
import re

router = APIRouter()

@router.get("/cumpleaños/{nombre}")
def saludar_cumpleaños(nombre: str):
    # 1. Validación de longitud
    if len(nombre) < 3:
        raise HTTPException(status_code=400, detail="El nombre es muy corto.")
    
    # 2. Validación de 5 consonantes juntas
    if re.search(r'[^aeiouAEIOUÁÉÍÓÚáéíóú]{5,}', nombre):
        raise HTTPException(status_code=400, detail="Eso no parece un nombre real, tiene demasiadas consonantes juntas.")

    # 3. Validación de 3 letras iguales juntas (Ejemplo: "Annnna")
    if re.search(r'(.)\1\1', nombre, re.IGNORECASE):
        raise HTTPException(status_code=400, detail="¡Hey! No puedes tener 3 letras iguales seguidas.")

    return {
        "mensaje": f"¡Feliz cumpleaños, {nombre}!",
        "deseo": "Que tengas un día increíble."
    }