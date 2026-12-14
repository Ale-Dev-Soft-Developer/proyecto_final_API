"""Capa de presentación para el recurso albums."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.entradas import solicitar_id, solicitar_texto
from negocio.negocio_albums import (get_albums,
                                    get_album_by_id,
                                    post_album,
                                    update_album,
                                    delete_album)


def _solicitar_id_album():
    """Solicita un ID de álbum dentro del rango disponible."""
    return solicitar_id('álbum', 1, 100)


def obtener_albums():
    """Consulta los álbumes en negocio y los muestra en una tabla."""
    tabla = get_albums(PrettyTable(hrules=HRuleStyle.ALL))
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_album_por_id():
    """Solicita un ID y muestra el álbum correspondiente."""
    album = get_album_by_id(_solicitar_id_album())
    if album is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['ID', 'ID USUARIO', 'TITULO']
    tabla.add_row([album['id'], album['userId'], album['title']])
    print(tabla)


def crear_album():
    """Solicita los datos requeridos y crea un álbum."""
    id_usuario = solicitar_id('usuario', 1, 10)
    titulo = solicitar_texto('Título del álbum: ')

    post_album(id_usuario, titulo)


def actualizar_album():
    """Solicita los datos de un álbum y actualiza sus campos."""
    id_album = _solicitar_id_album()
    id_usuario = solicitar_id('usuario', 1, 10)
    titulo = solicitar_texto('Nuevo título del álbum: ')

    update_album(id_album, id_usuario, titulo)


def eliminar_album():
    """Solicita el ID de un álbum y lo elimina."""
    delete_album(_solicitar_id_album())
