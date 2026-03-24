"""Módulo de handlers de lógica de negocio"""
from .operaciones_basicas import (
    crear_handler_ordenar,
    crear_handler_ordenar_moderno,
    crear_handler_comparar,
    crear_handler_limpiar
)
from .extraccion import (
    crear_handler_extraer_columnas,
    crear_handler_extraer_filas,
    crear_handler_extraer_combinado
)

__all__ = [
    # operaciones_basicas
    'crear_handler_ordenar',
    'crear_handler_ordenar_moderno',
    'crear_handler_comparar',
    'crear_handler_limpiar',
    # extraccion
    'crear_handler_extraer_columnas',
    'crear_handler_extraer_filas',
    'crear_handler_extraer_combinado'
]
