"""Capa de presentación para el recurso users."""

from prettytable import PrettyTable, HRuleStyle
from auxiliares.entradas import solicitar_id, solicitar_texto
from negocio.negocio_users import (get_users,
                                   get_user_by_id,
                                   armar_usuario,
                                   post_user,
                                   update_user,
                                   delete_user)


def _solicitar_id_usuario():
    """Solicita un ID de usuario dentro del rango disponible."""
    return solicitar_id('usuario', 1, 10)


def _solicitar_datos_usuario(prefijo=''):
    """Solicita todos los datos de un usuario y devuelve el diccionario armado."""
    nombre = solicitar_texto(f'{prefijo}Nombre: ')
    username = solicitar_texto(f'{prefijo}Nombre de usuario: ')
    correo = solicitar_texto(f'{prefijo}Correo: ')
    telefono = solicitar_texto(f'{prefijo}Teléfono: ')
    sitio_web = solicitar_texto(f'{prefijo}Sitio web: ')

    print('--- Dirección ---')
    direccion = {
        'street': solicitar_texto('Calle: '),
        'suite': solicitar_texto('Departamento/Suite: '),
        'city': solicitar_texto('Ciudad: '),
        'zipcode': solicitar_texto('Código postal: '),
        'geo': {
            'lat': solicitar_texto('Latitud: '),
            'lng': solicitar_texto('Longitud: ')
        }
    }

    print('--- Empresa ---')
    empresa = {
        'name': solicitar_texto('Nombre de la empresa: '),
        'catchPhrase': solicitar_texto('Eslogan: '),
        'bs': solicitar_texto('Rubro (bs): ')
    }

    return armar_usuario(nombre, username, correo, telefono, sitio_web,
                         direccion, empresa)


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla = get_users(PrettyTable(hrules=HRuleStyle.ALL))
    if len(tabla.rows) > 0:
        print(tabla)


def obtener_user_por_id():
    """Solicita un ID y muestra el detalle completo del usuario."""
    usuario = get_user_by_id(_solicitar_id_usuario())
    if usuario is None:
        return

    direccion = usuario['address']
    empresa = usuario['company']

    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Campo', 'Valor']
    tabla.align = 'l'
    tabla.add_rows([
        ['Id', usuario['id']],
        ['Nombre', usuario['name']],
        ['Usuario', usuario['username']],
        ['Correo', usuario['email']],
        ['Teléfono', usuario['phone']],
        ['Sitio web', usuario['website']],
        ['Dirección', f"{direccion['street']}, {direccion['suite']}"],
        ['Ciudad', direccion['city']],
        ['Código postal', direccion['zipcode']],
        ['Coordenadas', f"{direccion['geo']['lat']}, {direccion['geo']['lng']}"],
        ['Empresa', empresa['name']],
        ['Eslogan', empresa['catchPhrase']],
        ['Rubro', empresa['bs']],
    ])
    print(tabla)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    post_user(_solicitar_datos_usuario())


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_usuario = _solicitar_id_usuario()
    update_user(id_usuario, _solicitar_datos_usuario('Nuevo '))


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    delete_user(_solicitar_id_usuario())
