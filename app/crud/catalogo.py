from sqlalchemy.orm import Session
from app.models.catalogo import Categoria, Producto, ProductoVariante
from app.schemas.catalogo_schema import CategoriaCreate, ProductoCreate, ProductoVarianteCreate


# ------------------------
# Categoria
# ------------------------
def get_categorias(db: Session):
    return db.query(Categoria).all()


def create_categoria(db: Session, categoria: CategoriaCreate):
    db_categoria = Categoria(nombre=categoria.nombre)
    db.add(db_categoria)
    db.commit()
    db.refresh(db_categoria)
    return db_categoria


# ------------------------
# Producto
# ------------------------
def get_productos(db: Session):
    return db.query(Producto).all()


def create_producto(db: Session, producto: ProductoCreate):
    db_producto = Producto(
        nombre=producto.nombre,
        id_categoria=producto.id_categoria,
        marca=producto.marca
    )
    db.add(db_producto)
    db.commit()
    db.refresh(db_producto)
    return db_producto


# ------------------------
# ProductoVariante
# ------------------------
def get_variantes(db: Session):
    return db.query(ProductoVariante).all()


def create_variante(db: Session, variante: ProductoVarianteCreate):
    db_variante = ProductoVariante(
        id_producto=variante.id_producto,
        sku=variante.sku,
        talla=variante.talla,
        color=variante.color,
        precio=variante.precio,
        image_url=variante.image_url
    )
    db.add(db_variante)
    db.commit()
    db.refresh(db_variante)
    return db_variante
