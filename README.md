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
| Base de datos | MySQL |
| Lenguaje | _Por definir_ |
| Framework | _Por definir_ |
| Formato de datos | JSON |
| Control de versiones | Git / GitHub |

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

## 🛣️ Endpoints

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

Base de datos: `proyecto_api` (MySQL).

El modelo respeta la estructura anidada del JSON de JSONPlaceholder: cada objeto anidado tiene su propia tabla, relacionada mediante llaves foráneas.

```
users ──1:1──▶ address ──1:1──▶ geo
  │
  └───1:1──▶ company
```

| Tabla | Campos principales | Relación |
|---|---|---|
| `geo` | `id`, `lat`, `lng` | — |
| `address` | `id`, `street`, `suite`, `city`, `zipcode`, `geo_id` | FK → `geo` |
| `company` | `id`, `name`, `catchPhrase`, `bs` | — |
| `users` | `id`, `name`, `username`, `email`, `phone`, `website`, `address_id`, `company_id` | FK → `address`, FK → `company` |

> Las tablas para `posts`, `comments`, `albums`, `photos` y `todos` se irán agregando durante el desarrollo.

---

## ⚙️ Instalación

> Los pasos exactos dependen del lenguaje y framework que se definan.

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/Ale-Dev-Soft-Developer/proyecto_final_API.git
   cd proyecto_final_API
   ```
2. Crear la base de datos ejecutando el script SQL en MySQL.
3. Copiar `.env.example` a `.env` y completar las credenciales de la base de datos:
   ```
   DB_HOST=localhost
   DB_PORT=3306
   DB_USER=tu_usuario
   DB_PASSWORD=tu_contraseña
   DB_NAME=proyecto_api
   ```
4. Instalar dependencias y ejecutar el servidor _(por definir)_.

---

## 🗺️ Estado del proyecto

- [x] Repositorio y `.gitignore`
- [x] Modelo de base de datos para `users`
- [ ] Tablas para `posts`, `comments`, `albums`, `photos` y `todos`
- [ ] Definir lenguaje y framework
- [ ] Conexión a la base de datos
- [ ] Endpoints CRUD por recurso
- [ ] Manejo de errores y códigos de estado
- [ ] Pruebas de los endpoints

---

## 👤 Autor

**Ale** — Estudiante de Analista Programador, INACAP
GitHub: [@Ale-Dev-Soft-Developer](https://github.com/Ale-Dev-Soft-Developer)