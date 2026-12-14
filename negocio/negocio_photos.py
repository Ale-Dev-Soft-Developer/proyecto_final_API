"""Operaciones de negocio para el recurso photos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import photos_url
from auxiliares.respuestas import (respuesta_exitosa, mostrar_resultado)
from auxiliares.mensajes import (api_no_devolvio_fotos,
                                 no_se_obtuvieron_fotos,
                                 api_no_devolvio_fotos_album,
                                 no_se_obtuvieron_fotos_album,
                                 api_no_devuelve_foto,
                                 api_no_pudo_obtener_foto,
                                 foto_creada,
                                 no_se_pudo_crear_foto,
                                 info_foto,
                                 foto_actualizada,
                                 no_se_pudo_actualizar_foto,
                                 foto_eliminada,
                                 no_se_pudo_eliminar_foto)


def _configurar_tabla(tabla: PrettyTable):
    """Define las columnas y anchos de la tabla de fotos."""
    tabla.field_names = ['ID', 'ID ALBUM', 'TÍTULO', 'URL']
    tabla.max_width = {
        'ID': 6,
        'ID ALBUM': 8,
        'TÍTULO': 45,
        'URL': 40
    }


def _agregar_fotos(tabla: PrettyTable, fotos):
    """Agrega a la tabla una fila por cada foto recibida."""
    for photo in fotos:
        tabla.add_row([photo['id'], photo['albumId'], photo['title'], photo['url']])


def get_photos(tabla: PrettyTable):
    """Carga todas las fotos (5000) en la tabla recibida y la devuelve."""
    respuesta = requests.get(photos_url)

    if respuesta_exitosa(respuesta) and respuesta.content:
        _configurar_tabla(tabla)
        _agregar_fotos(tabla, respuesta.json())

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_fotos)
    else:
        print(no_se_obtuvieron_fotos)

    return tabla


def get_photos_by_album(tabla: PrettyTable, album_id):
    """Carga en la tabla solo las fotos del álbum indicado y la devuelve."""
    respuesta = requests.get(photos_url, params={'albumId': album_id})

    if respuesta_exitosa(respuesta) and respuesta.content and respuesta.json():
        _configurar_tabla(tabla)
        _agregar_fotos(tabla, respuesta.json())

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_fotos_album.format(album_id))
    else:
        print(no_se_obtuvieron_fotos_album.format(album_id))

    return tabla


def get_photo_by_id(photo_id):
    """Obtiene y devuelve una foto por su ID."""
    respuesta = requests.get(f'{photos_url}/{photo_id}')

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if respuesta_exitosa(respuesta):
        print(api_no_devuelve_foto.format(photo_id))
    else:
        print(api_no_pudo_obtener_foto.format(photo_id))

    return None


def post_photo(album_id, title, url, thumbnail_url):
    """Crea una foto asociada al álbum indicado (albumId)."""
    foto = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = requests.post(photos_url, json=foto)

    mostrar_resultado(respuesta,
                      foto_creada,
                      no_se_pudo_crear_foto,
                      info_foto)


def update_photo(photo_id, album_id, title, url, thumbnail_url):
    """Actualiza los datos de una foto existente."""
    foto_put = {
        'albumId': album_id,
        'title': title,
        'url': url,
        'thumbnailUrl': thumbnail_url
    }
    respuesta = requests.put(f'{photos_url}/{photo_id}', json=foto_put)

    mostrar_resultado(respuesta,
                      foto_actualizada,
                      no_se_pudo_actualizar_foto,
                      info_foto)


def delete_photo(photo_id):
    """Elimina la foto indicada por su ID."""
    respuesta = requests.delete(f'{photos_url}/{photo_id}')

    mostrar_resultado(respuesta,
                      foto_eliminada.format(photo_id),
                      no_se_pudo_eliminar_foto)
