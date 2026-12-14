"""Menús de la aplicación: menú principal y submenú CRUD de cada recurso."""

import requests
from auxiliares.menus import grupos
from presentacion import (presentacion_posts as posts,
                          presentacion_comments as comments,
                          presentacion_albums as albums,
                          presentacion_photos as photos,
                          presentacion_todos as todos,
                          presentacion_users as users)

# Opciones de cada recurso: (texto que se muestra, función que se ejecuta)
OPCIONES = {
    'posts': [
        ('Listar publicaciones', posts.obtener_posts),
        ('Buscar publicación por ID', posts.obtener_post_por_id),
        ('Crear publicación', posts.crear_post),
        ('Actualizar publicación', posts.actualizar_post),
        ('Eliminar publicación', posts.eliminar_post),
    ],
    'comments': [
        ('Listar comentarios', comments.obtener_comments),
        ('Buscar comentario por ID', comments.obtener_comment_por_id),
        ('Crear comentario', comments.crear_comment),
        ('Actualizar comentario', comments.actualizar_comment),
        ('Eliminar comentario', comments.eliminar_comment),
    ],
    'albums': [
        ('Listar álbumes', albums.obtener_albums),
        ('Buscar álbum por ID', albums.obtener_album_por_id),
        ('Crear álbum', albums.crear_album),
        ('Actualizar álbum', albums.actualizar_album),
        ('Eliminar álbum', albums.eliminar_album),
    ],
    'photos': [
        ('Listar fotos de un álbum', photos.obtener_photos_por_album),
        ('Listar todas las fotos (5000)', photos.obtener_photos),
        ('Buscar foto por ID', photos.obtener_photo_por_id),
        ('Crear foto', photos.crear_photo),
        ('Actualizar foto', photos.actualizar_photo),
        ('Eliminar foto', photos.eliminar_photo),
    ],
    'todos': [
        ('Listar tareas', todos.obtener_todos),
        ('Listar tareas de un usuario', todos.obtener_todos_por_usuario),
        ('Buscar tarea por ID', todos.obtener_todo_por_id),
        ('Crear tarea', todos.crear_todo),
        ('Actualizar tarea', todos.actualizar_todo),
        ('Eliminar tarea', todos.eliminar_todo),
    ],
    'users': [
        ('Listar usuarios', users.obtener_users),
        ('Buscar usuario por ID', users.obtener_user_por_id),
        ('Crear usuario', users.crear_user),
        ('Actualizar usuario', users.actualizar_user),
        ('Eliminar usuario', users.eliminar_user),
    ],
}


def _mostrar_titulo(titulo):
    """Muestra un título destacado."""
    print('\n' + '=' * 45)
    print(f' {titulo}')
    print('=' * 45)


def menu_recurso(recurso):
    """Muestra el submenú CRUD de un recurso hasta que el usuario vuelva."""
    opciones = OPCIONES[recurso]

    while True:
        _mostrar_titulo(f'MENÚ {recurso.upper()}')
        for numero, (texto, _) in enumerate(opciones, start=1):
            print(f'{numero}. {texto}')
        print('0. Volver al menú principal')

        eleccion = input('Seleccione una opción: ').strip()
        if eleccion == '0':
            return
        if eleccion.isdigit() and 1 <= int(eleccion) <= len(opciones):
            _, funcion = opciones[int(eleccion) - 1]
            try:
                funcion()
            except requests.exceptions.RequestException:
                print('No se pudo conectar con la API. Revise su conexión a internet.')
        else:
            print('Opción no válida, intente nuevamente.')


def menu_principal():
    """Muestra el menú principal con los recursos de JSONPlaceholder."""
    while True:
        _mostrar_titulo('API JSONPLACEHOLDER - MENÚ PRINCIPAL')
        for numero, recurso in grupos.items():
            print(f'{numero}. {recurso.capitalize()}')
        print('0. Salir')

        eleccion = input('Seleccione un recurso: ').strip()
        if eleccion == '0':
            print('¡Hasta luego!')
            return
        if eleccion in grupos:
            menu_recurso(grupos[eleccion])
        else:
            print('Opción no válida, intente nuevamente.')
