"""Capa de presentación para el recurso comments."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.entradas import solicitar_id, solicitar_texto
from negocio.negocio_comments import (get_comments,
                                      get_comment_by_id,
                                      post_comments,
                                      update_comment,
                                      delete_comment)


def _solicitar_id_comentario():
    """Solicita un ID de comentario dentro del rango disponible."""
    return solicitar_id('comentario', 1, 500)


def obtener_comments():
    """Consulta los comentarios en negocio y los muestra en una tabla."""
    tabla = get_comments(PrettyTable(hrules=HRuleStyle.ALL))
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_comment_por_id():
    """Solicita un ID y muestra el comentario correspondiente."""
    comentario = get_comment_by_id(_solicitar_id_comentario())
    if comentario is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.max_width = {'Campo': 15, 'Valor': 80}
    tabla.add_rows([
        ['Id', comentario['id']],
        ['Id Publicación', comentario['postId']],
        ['Nombre', comentario['name']],
        ['Correo', comentario['email']],
        ['Contenido', comentario['body']],
    ])
    print(tabla)


def crear_comment():
    """Solicita los datos requeridos y crea un comentario."""
    id_post = solicitar_id('publicación', 1, 100)
    nombre = solicitar_texto('Nombre del comentario: ')
    correo = solicitar_texto('Correo: ')
    contenido = solicitar_texto('Contenido del comentario: ')

    post_comments(id_post, nombre, correo, contenido)


def actualizar_comment():
    """Solicita los datos de un comentario y actualiza sus campos."""
    id_comentario = _solicitar_id_comentario()
    id_post = solicitar_id('publicación', 1, 100)
    nombre = solicitar_texto('Nuevo nombre del comentario: ')
    correo = solicitar_texto('Nuevo correo: ')
    contenido = solicitar_texto('Nuevo contenido del comentario: ')

    update_comment(id_comentario, id_post, nombre, correo, contenido)


def eliminar_comment():
    """Solicita el ID de un comentario y lo elimina."""
    delete_comment(_solicitar_id_comentario())
