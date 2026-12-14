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
        ('Consultar todos los posts', posts.obtener_posts),
        ('Consultar post por ID', posts.obtener_post_por_id),
        ('Crear post', posts.crear_post),
        ('Actualizar post', posts.actualizar_post),
        ('Eliminar post', posts.eliminar_post),
    ],
    'comments': [
        ('Consultar todos los comments', comments.obtener_comments),
        ('Consultar comment por ID', comments.obtener_comment_por_id),
        ('Crear comment', comments.crear_comment),
        ('Actualizar comment', comments.actualizar_comment),
        ('Eliminar comment', comments.eliminar_comment),
    ],
    'albums': [
        ('Consultar todos los albums', albums.obtener_albums),
        ('Consultar album por ID', albums.obtener_album_por_id),
        ('Crear album', albums.crear_album),
        ('Actualizar album', albums.actualizar_album),
        ('Eliminar album', albums.eliminar_album),
    ],
    'photos': [
        ('Consultar todos los photos (5000)', photos.obtener_photos),
        ('Consultar photo por ID', photos.obtener_photo_por_id),
        ('Crear photo', photos.crear_photo),
        ('Actualizar photo', photos.actualizar_photo),
        ('Eliminar photo', photos.eliminar_photo),
        ('Consultar photos de un album', photos.obtener_photos_por_album),
    ],
    'todos': [
        ('Consultar todos los todos', todos.obtener_todos),
        ('Consultar todo por ID', todos.obtener_todo_por_id),
        ('Crear todo', todos.crear_todo),
        ('Actualizar todo', todos.actualizar_todo),
        ('Eliminar todo', todos.eliminar_todo),
        ('Consultar todos de un usuario', todos.obtener_todos_por_usuario),
    ],
    'users': [
        ('Consultar todos los users', users.obtener_users),
        ('Consultar user por ID', users.obtener_user_por_id),
        ('Crear user', users.crear_user),
        ('Actualizar user', users.actualizar_user),
        ('Eliminar user', users.eliminar_user),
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
        print('0. Regresar al menú principal')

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
