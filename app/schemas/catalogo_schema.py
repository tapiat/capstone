from pydantic import BaseModel, Field
from typing import Optional


# ------------------------
# Categoria
# ------------------------
class CategoriaBase(BaseModel):
    nombre: str = Field(..., max_length=50)


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaOut(BaseModel):
    id_categoria: int
    nombre: str

    class Config:
        from_attributes = True


# ------------------------
# Producto
# ------------------------
class ProductoBase(BaseModel):
    nombre: str = Field(..., max_length=100)
    id_categoria: int
    marca: Optional[str] = None


class ProductoCreate(ProductoBase):
    pass


class ProductoOut(BaseModel):
    id_producto: int
    nombre: str
    id_categoria: int
    marca: Optional[str]

    class Config:
        from_attributes = True


# ------------------------
# ProductoVariante
# ------------------------
class ProductoVarianteBase(BaseModel):
    id_producto: int
    sku: str = Field(..., max_length=40)
    talla: Optional[str] = None
    color: Optional[str] = None
    precio: float
    image_url: Optional[str] = None


class ProductoVarianteCreate(ProductoVarianteBase):
    pass


class ProductoVarianteOut(BaseModel):
    id_variante: int
    id_producto: int
    sku: str
    talla: Optional[str]
    color: Optional[str]
    precio: float
    image_url: Optional[str]

    class Config:
        from_attributes = True
