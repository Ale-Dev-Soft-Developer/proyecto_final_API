"""Capa de presentación para el recurso photos."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.entradas import solicitar_id, solicitar_texto
from negocio.negocio_photos import (get_photos,
                                    get_photos_by_album,
                                    get_photo_by_id,
                                    post_photo,
                                    update_photo,
                                    delete_photo)


def _solicitar_id_foto():
    """Solicita un ID de foto dentro del rango disponible."""
    return solicitar_id('foto', 1, 5000)


def obtener_photos():
    """Consulta todas las fotos (5000) y las muestra en una tabla."""
    tabla = get_photos(PrettyTable(hrules=HRuleStyle.ALL))
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_photos_por_album():
    """Solicita un ID de álbum y muestra solo sus fotos."""
    id_album = solicitar_id('álbum', 1, 100)
    tabla = get_photos_by_album(PrettyTable(hrules=HRuleStyle.ALL), id_album)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    foto = get_photo_by_id(_solicitar_id_foto())
    if foto is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_rows([
        ['Id', foto['id']],
        ['Id Álbum', foto['albumId']],
        ['Título', foto['title']],
        ['URL', foto['url']],
        ['Miniatura', foto['thumbnailUrl']],
    ])
    print(tabla)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    id_album = solicitar_id('álbum', 1, 100)
    titulo = solicitar_texto('Título de la foto: ')
    url = solicitar_texto('URL de la foto: ')
    miniatura = solicitar_texto('URL de la miniatura: ')

    post_photo(id_album, titulo, url, miniatura)


def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_foto = _solicitar_id_foto()
    id_album = solicitar_id('álbum', 1, 100)
    titulo = solicitar_texto('Nuevo título de la foto: ')
    url = solicitar_texto('Nueva URL de la foto: ')
    miniatura = solicitar_texto('Nueva URL de la miniatura: ')

    update_photo(id_foto, id_album, titulo, url, miniatura)


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    delete_photo(_solicitar_id_foto())
