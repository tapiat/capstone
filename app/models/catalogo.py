from sqlalchemy import Column, Integer, String, ForeignKey, Float
from sqlalchemy.orm import relationship
from app.database.connection import Base


# ========================
# Categoria
# ========================
class Categoria(Base):
    __tablename__ = "categoria"

    id_categoria = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50), unique=True, nullable=False)

    productos = relationship("Producto", back_populates="categoria")


# ========================
# Producto
# ========================
class Producto(Base):
    __tablename__ = "producto"

    id_producto = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    id_categoria = Column(Integer, ForeignKey("categoria.id_categoria"), nullable=False)
    marca = Column(String(60), nullable=True)

    categoria = relationship("Categoria", back_populates="productos")
    variantes = relationship("ProductoVariante", back_populates="producto")


# ========================
# ProductoVariante
# ========================
class ProductoVariante(Base):
    __tablename__ = "producto_variante"

    id_variante = Column(Integer, primary_key=True, index=True)
    id_producto = Column(Integer, ForeignKey("producto.id_producto"), nullable=False)
    sku = Column(String(40), unique=True, nullable=False)
    talla = Column(String(20), nullable=True)
    color = Column(String(30), nullable=True)
    precio = Column(Float, nullable=False)
    image_url = Column(String(400), nullable=True)

    producto = relationship("Producto", back_populates="variantes")
