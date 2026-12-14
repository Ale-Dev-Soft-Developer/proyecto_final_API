"""Operaciones de negocio para el recurso todos de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import todos_url
from auxiliares.respuestas import respuesta_exitosa, mostrar_resultado
from auxiliares.mensajes import (api_no_devolvio_tareas,
                                 no_se_obtuvieron_tareas,
                                 api_no_devolvio_tareas_usuario,
                                 no_se_obtuvieron_tareas_usuario,
                                 api_no_devuelve_tarea,
                                 api_no_pudo_obtener_tarea,
                                 tarea_creada,
                                 no_se_pudo_crear_tarea,
                                 info_tarea,
                                 tarea_actualizada,
                                 no_se_pudo_actualizar_tarea,
                                 tarea_eliminada,
                                 no_se_pudo_eliminar_tarea)


def _configurar_tabla(tabla: PrettyTable):
    """Define las columnas y anchos de la tabla de tareas."""
    tabla.field_names = ['Id', 'Id Usuario', 'Titulo', 'Estado']
    tabla.max_width = {
        'Id': 6,
        'Id Usuario': 8,
        'Titulo': 60,
        'Estado': 10
    }


def _agregar_tareas(tabla: PrettyTable, tareas):
    """Agrega a la tabla una fila por cada tarea recibida."""
    
    for to_do in tareas:
        tabla.add_row([to_do['id'], to_do['userId'], to_do['title'],
                       'Si' if to_do['completed'] else 'No'])


def get_todos(tabla: PrettyTable):
    """Carga todas las tareas (200) en la tabla recibida y la devuelve."""
    respuesta = requests.get(todos_url)

    if respuesta_exitosa(respuesta) and respuesta.content:
        _configurar_tabla(tabla)
        _agregar_tareas(tabla, respuesta.json())

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_tareas)
    else:
        print(no_se_obtuvieron_tareas)

    return tabla


def get_todos_by_user(tabla: PrettyTable, user_id):
    """Carga en la tabla solo las tareas del usuario indicado y la devuelve."""
    respuesta = requests.get(todos_url, params={'userId': user_id})

    if respuesta_exitosa(respuesta) and respuesta.content and respuesta.json():
        _configurar_tabla(tabla)
        _agregar_tareas(tabla, respuesta.json())

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_tareas_usuario.format(user_id))
    else:
        print(no_se_obtuvieron_tareas_usuario.format(user_id))

    return tabla


def get_todo_by_id(to_do_id):
    """Obtiene y devuelve una tarea por su ID."""
    respuesta = requests.get(f'{todos_url}/{to_do_id}')

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if respuesta_exitosa(respuesta):
        print(api_no_devuelve_tarea.format(to_do_id))
    else:
        print(api_no_pudo_obtener_tarea.format(to_do_id))

    return None


def post_todo(user_id, title, completed):
    """Crea una tarea asociada al usuario indicado (userId)."""
    to_do = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = requests.post(todos_url, json=to_do)

    mostrar_resultado(respuesta,
                      tarea_creada,
                      no_se_pudo_crear_tarea,
                      info_tarea)


def update_todo(to_do_id, user_id, title, completed):
    """Actualiza los datos de una tarea existente."""
    to_do = {
        'userId': user_id,
        'title': title,
        'completed': completed
    }
    respuesta = requests.put(f'{todos_url}/{to_do_id}', json=to_do)

    mostrar_resultado(respuesta,
                      tarea_actualizada,
                      no_se_pudo_actualizar_tarea,
                      info_tarea)


def delete_todo(to_do_id):
    """Elimina la tarea indicada por su ID."""
    respuesta = requests.delete(f'{todos_url}/{to_do_id}')

    mostrar_resultado(respuesta,
                      tarea_eliminada.format(to_do_id),
                      no_se_pudo_eliminar_tarea)
