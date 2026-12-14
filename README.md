# Proyecto Final API

API REST construida a partir de los recursos de [JSONPlaceholder](https://jsonplaceholder.typicode.com/), con una base de datos MySQL propia que replica la estructura de sus datos.

Proyecto final del ramo **Programación Orientada a Objetos (OOP)** de la carrera Analista Programador, INACAP.

---

## 📌 Objetivo

Diseñar e implementar una API que permita realizar operaciones **CRUD** (Create, Read, Update, Delete) sobre los recursos de JSONPlaceholder, respetando la estructura original de su JSON y persistiendo los datos en una base de datos relacional.

---

## 🧱 Tecnologías

| Capa | Tecnología |
|---|---|
| Lenguaje | Python 3 |
| Base de datos | MySQL |
| ORM | [Peewee](https://docs.peewee-orm.com/) |
| Driver MySQL | PyMySQL |
| Variables de entorno | python-decouple |
| Cliente HTTP | requests |
| Tablas en consola | prettytable |
| Formato de datos | JSON |
| Control de versiones | Git / GitHub |

---

## 🏗️ Arquitectura

El proyecto está organizado en **capas**, separando responsabilidades:

| Capa | Carpeta | Responsabilidad |
|---|---|---|
| Presentación | `presentacion/` | Menús, ingreso de datos y tablas en consola |
| Negocio | `negocio/` | Peticiones HTTP a JSONPlaceholder (CRUD por recurso) |
| Datos | `datos/` | Conexión a MySQL, modelos ORM y scripts SQL |
| Auxiliares | `auxiliares/` | Utilidades de apoyo |

### Estructura de carpetas

```
API/
├── main.py                     # Punto de entrada del proyecto
├── requirements.txt            # Dependencias de Python
├── .env                        # Credenciales de la base de datos
├── auxiliares/
│   └── privado/                # Archivos con credenciales reales (ignorado por Git)
├── datos/
│   ├── conexion.py             # Conexión a MySQL leyendo el .env
│   ├── modelos/                # Modelos Peewee (una clase por tabla)
│   │   ├── models.py           # BaseModel: modelo base con la conexión
│   │   ├── geo.py
│   │   ├── address.py
│   │   ├── company.py
│   │   ├── user.py
│   │   ├── post.py
│   │   ├── comment.py
│   │   ├── todo.py
│   │   ├── album.py
│   │   └── photo.py
│   ├── repositorios/           # Acceso a datos (en desarrollo)
│   └── sql/                    # Scripts SQL organizados por fecha
├── negocio/                    # Lógica de negocio (en desarrollo)
└── presentacion/               # Endpoints de la API (en desarrollo)
```

---

## 🔄 ¿Cómo funciona?

```
Cliente (Frontend)  ──  Request (HTTP/S + JSON)  ──▶  API  ──▶  Servidor (Backend)  ──▶  MySQL
                    ◀──  Response (JSON)         ──
```

1. El cliente envía una petición HTTP (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`).
2. La API la recibe, valida los datos y ejecuta la operación en la base de datos.
3. El servidor responde con los datos en formato JSON y un código de estado HTTP.

| Método HTTP | Operación CRUD | Descripción |
|---|---|---|
| `POST` | Create | Crear un registro |
| `GET` | Read | Obtener uno o varios registros |
| `PUT` | Update | Reemplazar un registro completo |
| `PATCH` | Update | Modificar campos específicos |
| `DELETE` | Delete | Eliminar un registro |

---

## 📚 Recursos

Basados en los 6 recursos de JSONPlaceholder:

| Recurso | Descripción | Relación |
|---|---|---|
| `/users` | Usuarios | — |
| `/posts` | Publicaciones | Pertenece a un usuario (`userId`) |
| `/comments` | Comentarios | Pertenece a un post (`postId`) |
| `/albums` | Álbumes | Pertenece a un usuario (`userId`) |
| `/photos` | Fotos | Pertenece a un álbum (`albumId`) |
| `/todos` | Tareas | Pertenece a un usuario (`userId`) |

---

## 🛣️ Endpoints (planificados)

Ejemplo con el recurso `users` (el mismo patrón se aplica a los demás):

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/users` | Lista todos los usuarios |
| `GET` | `/users/:id` | Obtiene un usuario por id |
| `POST` | `/users` | Crea un usuario |
| `PUT` | `/users/:id` | Reemplaza un usuario |
| `PATCH` | `/users/:id` | Modifica campos de un usuario |
| `DELETE` | `/users/:id` | Elimina un usuario |

Rutas anidadas y filtros:

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/users/:id/posts` | Posts de un usuario |
| `GET` | `/posts/:id/comments` | Comentarios de un post |
| `GET` | `/albums/:id/photos` | Fotos de un álbum |
| `GET` | `/posts?userId=1` | Filtrar posts por usuario |

---

## 🗄️ Base de datos

Base de datos: `proyecto_api` (MySQL). Script de creación: `datos/sql/2026/11/24_13.00_CREATE_DB.sql`.

El modelo respeta la estructura del JSON de JSONPlaceholder: cada objeto anidado (`address`, `geo`, `company`) tiene su propia tabla, relacionada mediante llaves foráneas.

### Diagrama de relaciones

```
geo ◀──1:1── address ◀──1:1── users ──1:1──▶ company
                                 │
               ┌─────────────────┼─────────────────┐
               │1:N              │1:N              │1:N
             posts             todos             albums
               │1:N                                │1:N
            comments                            photos
```

### Tablas

Orden de creación (cada tabla se crea después de las que referencia):

| # | Tabla | Campos | Llaves foráneas |
|---|---|---|---|
| 1 | `geo` | `id`, `lat` DECIMAL(8,6), `lng` DECIMAL(9,6) | — |
| 2 | `address` | `id`, `street`, `suite`, `city`, `zipcode`, `geoId` | `geoId` → `geo` (único) |
| 3 | `company` | `id`, `name`, `catchPhrase`, `bs` | — |
| 4 | `users` | `id`, `name`, `username` (único), `email` (único), `phone`, `website`, `addressId`, `companyId` | `addressId` → `address`, `companyId` → `company` (únicos) |
| 5 | `posts` | `id`, `title`, `body` TEXT, `userId` | `userId` → `users` |
| 6 | `comments` | `id`, `name`, `email`, `body` TEXT, `postId` | `postId` → `posts` |
| 7 | `todos` | `id`, `title`, `completed` BOOLEAN, `userId` | `userId` → `users` |
| 8 | `albums` | `id`, `title`, `userId` | `userId` → `users` |
| 9 | `photos` | `id`, `title`, `url`, `thumbnailUrl`, `albumId` | `albumId` → `albums` |

### Modelos ORM (Peewee)

Cada tabla tiene su clase en `datos/modelos/`. Todas heredan de `BaseModel`, que define la conexión a la base de datos:

```python
class BaseModel(Model):
    class Meta:
        database = database
```

Cada modelo indica su tabla con `class Meta: table_name = '...'` y sus llaves foráneas con `column_name` para coincidir con los nombres en MySQL (por ejemplo, `userId`).

---

## 🖥️ Aplicación de consola

La aplicación es un cliente de consola que consume la API de JSONPlaceholder con `requests` y muestra los resultados en tablas con `prettytable`.

Organización por capas:

| Capa | Archivos | Responsabilidad |
|---|---|---|
| Presentación | `presentacion/presentacion_*.py` | Menús, pedir datos al usuario y mostrar tablas |
| Negocio | `negocio/negocio_*.py` | Peticiones HTTP (GET, POST, PUT, DELETE) a JSONPlaceholder |
| Auxiliares | `auxiliares/` | URLs, mensajes, validación de entradas y manejo de respuestas |
| Datos | `datos/` | Modelos Peewee y scripts SQL de la base `proyecto_api` |

Cada recurso (`posts`, `comments`, `albums`, `photos`, `todos`, `users`) tiene su CRUD completo: listar, buscar por ID, crear, actualizar y eliminar. Además, `photos` permite listar las fotos de un álbum y `todos` las tareas de un usuario.

> JSONPlaceholder simula las operaciones de crear, actualizar y eliminar: responde como si funcionaran, pero no guarda los cambios.

---

## ⚙️ Instalación y uso (macOS)

**Requisitos:** Python 3 y conexión a internet.

1. **Clonar el repositorio:**
   ```bash
   git clone https://github.com/Ale-Dev-Soft-Developer/proyecto_final_API.git
   cd proyecto_final_API
   ```

2. **Crear y activar el entorno virtual:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Instalar las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Ejecutar la aplicación:**
   ```bash
   python main.py
   ```

5. **Navegar por los menús:** elegir un recurso en el menú principal y luego la operación. Con `0` se vuelve atrás o se sale.

### Base de datos (opcional)

La carpeta `datos/` contiene el modelo de la base `proyecto_api` en MySQL y sus modelos Peewee. Para crearla:

- Ejecutar `datos/sql/2026/11/24_13.00_CREATE_DB.sql`.
- Ejecutar `datos/sql/2026/11/2026.11.30_CREATE_USER.sql`, reemplazando `TU_PASSWORD`.
- Completar el `.env` con `host`, `port`, `user`, `password` y `db`.

---

## 🗺️ Estado del proyecto

- [x] Repositorio, `.gitignore` y entorno virtual
- [x] Script SQL y modelos Peewee de las 9 tablas
- [x] Capa de negocio: CRUD de los 6 recursos
- [x] Capa de presentación: tablas y formularios por recurso
- [x] Menú principal y submenús
- [x] Validación de entradas (IDs en rango, campos obligatorios, sí/no)
- [x] Manejo de errores de la API y de conexión

---

## 👤 Autor

**Alejandro Gutiérrez** — Estudiante de Analista Programador, INACAP
GitHub: [@Ale-Dev-Soft-Developer](https://github.com/Ale-Dev-Soft-Developer)
