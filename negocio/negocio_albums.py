"""Operaciones de negocio para el recurso albums de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import albums_url
from auxiliares.respuestas import respuesta_exitosa, mostrar_resultado
from auxiliares.mensajes import (api_no_devolvio_albums,
                                 no_se_obtuvieron_albums,
                                 api_no_devuelve_album,
                                 api_no_pudo_obtener_album,
                                 album_creado,
                                 no_se_pudo_crear_album,
                                 info_album,
                                 album_actualizado,
                                 no_se_pudo_actualizar_album,
                                 album_eliminado,
                                 no_se_pudo_eliminar_album)


def get_albums(tabla: PrettyTable):
    """Carga los álbumes en la tabla recibida y la devuelve."""
    respuesta = requests.get(albums_url)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['ID', 'ID USUARIO', 'TITULO']
        tabla.max_width = {
            'ID': 6,
            'ID USUARIO': 8,
            'TITULO': 70
        }

        for album in respuesta.json():
            tabla.add_row([album['id'], album['userId'], album['title']])

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_albums)
    else:
        print(no_se_obtuvieron_albums)

    return tabla


def get_album_by_id(album_id):
    """Obtiene y devuelve un álbum por su ID."""
    respuesta = requests.get(f'{albums_url}/{album_id}')

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if respuesta_exitosa(respuesta):
        print(api_no_devuelve_album.format(album_id))
    else:
        print(api_no_pudo_obtener_album.format(album_id))

    return None


def post_album(user_id, title):
    """Crea un álbum asociado al usuario indicado (userId)."""
    album = {
        'userId': user_id,
        'title': title
    }
    respuesta = requests.post(albums_url, json=album)

    mostrar_resultado(respuesta,
                      album_creado,
                      no_se_pudo_crear_album,
                      info_album)


def update_album(album_id, user_id, title):
    """Actualiza los datos de un álbum existente."""
    album_put = {
        'userId': user_id,
        'title': title
    }
    respuesta = requests.put(f'{albums_url}/{album_id}', json=album_put)

    mostrar_resultado(respuesta,
                      album_actualizado,
                      no_se_pudo_actualizar_album,
                      info_album)


def delete_album(album_id):
    """Elimina el álbum indicado por su ID."""
    respuesta = requests.delete(f'{albums_url}/{album_id}')

    mostrar_resultado(respuesta,
                      album_eliminado.format(album_id),
                      no_se_pudo_eliminar_album)
