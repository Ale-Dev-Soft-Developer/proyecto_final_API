"""Capa de presentación para el recurso todos."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.entradas import solicitar_id, solicitar_texto, solicitar_si_no
from negocio.negocio_todos import (get_todos,
                                   get_todos_by_user,
                                   get_todo_by_id,
                                   post_todo,
                                   update_todo,
                                   delete_todo)


def _solicitar_id_tarea():
    """Solicita un ID de tarea dentro del rango disponible."""
    return solicitar_id('tarea', 1, 200)


def obtener_todos():
    """Consulta todas las tareas y las muestra en una tabla."""
    tabla = get_todos(PrettyTable(hrules=HRuleStyle.ALL))
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_todos_por_usuario():
    """Solicita un ID de usuario y muestra solo sus tareas."""
    id_usuario = solicitar_id('usuario', 1, 10)
    tabla = get_todos_by_user(PrettyTable(hrules=HRuleStyle.ALL), id_usuario)
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_todo_por_id():
    """Solicita un ID y muestra la tarea correspondiente."""
    tarea = get_todo_by_id(_solicitar_id_tarea())
    if tarea is None:
        return

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Titulo', 'Estado']
    tabla.add_row([tarea['id'], tarea['userId'], tarea['title'],
                   'Si' if tarea['completed'] else 'No'])
    print(tabla)


def crear_todo():
    """Solicita los datos requeridos y crea una tarea."""
    id_usuario = solicitar_id('usuario', 1, 10)
    titulo = solicitar_texto('Título de la tarea: ')
    completada = solicitar_si_no('¿La tarea está completada?')

    post_todo(id_usuario, titulo, completada)


def actualizar_todo():
    """Solicita los datos de una tarea y actualiza sus campos."""
    id_tarea = _solicitar_id_tarea()
    id_usuario = solicitar_id('usuario', 1, 10)
    titulo = solicitar_texto('Nuevo título de la tarea: ')
    completada = solicitar_si_no('¿La tarea está completada?')

    update_todo(id_tarea, id_usuario, titulo, completada)


def eliminar_todo():
    """Solicita el ID de una tarea y la elimina."""
    delete_todo(_solicitar_id_tarea())
