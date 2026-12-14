"""Operaciones de negocio para el recurso comments de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import comments_url
from auxiliares.respuestas import (respuesta_exitosa, mostrar_resultado)
from auxiliares.mensajes import (api_no_devolvio_comentarios,
                                 no_se_obtuvieron_comentarios,
                                 api_no_devuelve_comentario,
                                 api_no_pudo_obtener_comentario,
                                 comentario_creado,
                                 no_se_pudo_crear_comentario,
                                 info_comentario,
                                 comentario_actualizado,
                                 no_se_pudo_actualizar_comentario,
                                 comentario_eliminado,
                                 no_se_pudo_eliminar_comentario)


def get_comments(tabla: PrettyTable):
    """Carga los comentarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(comments_url)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['ID', 'ID PUBLICACION', 'NOMBRE', 'CORREO', 'CONTENIDO']
        tabla.max_width = {
            'ID': 6,
            'ID PUBLICACION': 8,
            'NOMBRE': 25,
            'CORREO': 25,
            'CONTENIDO': 60
        }

        for comment in respuesta.json():
            tabla.add_row([comment['id'], comment['postId'], comment['name'],
                           comment['email'], comment['body']])

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_comentarios)
    else:
        print(no_se_obtuvieron_comentarios)

    return tabla


def get_comment_by_id(comment_id):
    """Obtiene y devuelve un comentario por su ID."""
    respuesta = requests.get(f'{comments_url}/{comment_id}')

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if respuesta_exitosa(respuesta):
        print(api_no_devuelve_comentario.format(comment_id))
    else:
        print(api_no_pudo_obtener_comentario.format(comment_id))

    return None


def post_comments(post_id, name, email, body):
    """Crea un comentario asociado a la publicación indicada (postId)."""
    comentario = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = requests.post(comments_url, json=comentario)

    mostrar_resultado(respuesta,
                      comentario_creado,
                      no_se_pudo_crear_comentario,
                      info_comentario)


def update_comment(comment_id, post_id, name, email, body):
    """Actualiza los datos de un comentario existente."""
    comentario_put = {
        'postId': post_id,
        'name': name,
        'email': email,
        'body': body
    }
    respuesta = requests.put(f'{comments_url}/{comment_id}', json=comentario_put)

    mostrar_resultado(respuesta,
                      comentario_actualizado,
                      no_se_pudo_actualizar_comentario,
                      info_comentario)


def delete_comment(comment_id):
    """Elimina el comentario indicado por su ID."""
    respuesta = requests.delete(f'{comments_url}/{comment_id}')

    mostrar_resultado(respuesta,
                      comentario_eliminado.format(comment_id),
                      no_se_pudo_eliminar_comentario)
