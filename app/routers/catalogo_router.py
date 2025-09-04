from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database.connection import get_db
from app.schemas.catalogo_schema import (
    CategoriaCreate, CategoriaOut,
    ProductoCreate, ProductoOut,
    ProductoVarianteCreate, ProductoVarianteOut
)
from app.crud import catalogo as crud_catalogo

router = APIRouter(
    prefix="/catalogo",
    tags=["catalogo"]
)

# ------------------------
# Categoria
# ------------------------
@router.get("/categorias", response_model=List[CategoriaOut])
def listar_categorias(db: Session = Depends(get_db)):
    return crud_catalogo.get_categorias(db)


@router.post("/categorias", response_model=CategoriaOut)
def crear_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db)):
    return crud_catalogo.create_categoria(db, categoria)


# ------------------------
# Producto
# ------------------------
@router.get("/productos", response_model=List[ProductoOut])
def listar_productos(db: Session = Depends(get_db)):
    return crud_catalogo.get_productos(db)


@router.post("/productos", response_model=ProductoOut)
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    return crud_catalogo.create_producto(db, producto)


# ------------------------
# ProductoVariante
# ------------------------
@router.get("/variantes", response_model=List[ProductoVarianteOut])
def listar_variantes(db: Session = Depends(get_db)):
    return crud_catalogo.get_variantes(db)


@router.post("/variantes", response_model=ProductoVarianteOut)
def crear_variante(variante: ProductoVarianteCreate, db: Session = Depends(get_db)):
    return crud_catalogo.create_variante(db, variante)
