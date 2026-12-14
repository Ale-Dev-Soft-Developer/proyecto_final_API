"""Funciones de apoyo para procesar las respuestas de la API."""


def respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa (2xx)."""
    return 200 <= respuesta.status_code < 300


def mostrar_resultado(respuesta, mensaje_exito, mensaje_error, mensaje_info=None):
    """Muestra el resultado de una operación y devuelve True si fue exitosa.

    Si se entrega mensaje_info y la respuesta trae contenido, también
    muestra el JSON devuelto por la API.
    """
    if respuesta_exitosa(respuesta):
        print(mensaje_exito)
        if mensaje_info and respuesta.content:
            print(mensaje_info.format(respuesta.json()))
        return True

    print(f'{mensaje_error} (código HTTP {respuesta.status_code})')
    return False
