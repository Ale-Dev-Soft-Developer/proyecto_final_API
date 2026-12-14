"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable
from auxiliares.urls import users_url
from auxiliares.respuestas import respuesta_exitosa, mostrar_resultado
from auxiliares.mensajes import (api_no_devolvio_usuarios,
                                 no_se_obtuvieron_usuarios,
                                 api_no_devuelve_usuario,
                                 api_no_pudo_obtener_usuario,
                                 usuario_creado,
                                 no_se_pudo_crear_usuario,
                                 info_usuario,
                                 usuario_actualizado,
                                 no_se_pudo_actualizar_usuario,
                                 usuario_eliminado,
                                 no_se_pudo_eliminar_usuario)


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['ID', 'NOMBRE', 'USUARIO', 'CORREO', 'TELÉFONO',
                             'CIUDAD', 'EMPRESA', 'SITIO WEB']
        tabla.max_width = {
            'ID': 3,
            'NOMBRE': 24,
            'USUARIO': 16,
            'CORREO': 25,
            'TELÉFONO': 21,
            'CIUDAD': 14,
            'EMPRESA': 18,
            'SITIO WEB': 15
        }

        for user in respuesta.json():
            tabla.add_row([user['id'], user['name'], user['username'], user['email'],
                           user['phone'], user['address']['city'],
                           user['company']['name'], user['website']])

    elif respuesta_exitosa(respuesta):
        print(api_no_devolvio_usuarios)
    else:
        print(no_se_obtuvieron_usuarios)

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()

    if respuesta_exitosa(respuesta):
        print(api_no_devuelve_usuario.format(user_id))
    else:
        print(api_no_pudo_obtener_usuario.format(user_id))

    return None


def armar_usuario(name, username, email, phone, website, address, company):
    """Arma el diccionario de un usuario con la estructura de JSONPlaceholder.

    address debe incluir street, suite, city, zipcode y geo (lat, lng).
    company debe incluir name, catchPhrase y bs.
    """
    return {
        'name': name,
        'username': username,
        'email': email,
        'phone': phone,
        'website': website,
        'address': address,
        'company': company
    }


def post_user(usuario):
    """Crea un usuario a partir del diccionario recibido."""
    respuesta = requests.post(users_url, json=usuario)

    mostrar_resultado(respuesta,
                      usuario_creado,
                      no_se_pudo_crear_usuario,
                      info_usuario)


def update_user(user_id, usuario):
    """Actualiza los datos de un usuario existente."""
    respuesta = requests.put(f'{users_url}/{user_id}', json=usuario)

    mostrar_resultado(respuesta,
                      usuario_actualizado,
                      no_se_pudo_actualizar_usuario,
                      info_usuario)


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    mostrar_resultado(respuesta,
                      usuario_eliminado.format(user_id),
                      no_se_pudo_eliminar_usuario)
