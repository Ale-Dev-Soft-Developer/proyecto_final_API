CREATE DATABASE proyecto_api;
USE proyecto_api;

-- CREACION DE TABLAS PARA USERS
CREATE TABLE geo (
    id INT AUTO_INCREMENT,
    lat DECIMAL(8,6) NOT NULL,
    lng DECIMAL(9,6) NOT NULL,

    CONSTRAINT pk_geo PRIMARY KEY (id)
) COMMENT = 'Datos de ubicacion, latitud y longitud';


CREATE TABLE address (
    id INT AUTO_INCREMENT,
    street VARCHAR(100) NOT NULL,
    suite VARCHAR(50) NOT NULL,
    city VARCHAR(50) NOT NULL,
    zipcode VARCHAR(20) NOT NULL,
    geoId INT NOT NULL,

    CONSTRAINT pk_address PRIMARY KEY (id),
    CONSTRAINT fk_address_geo FOREIGN KEY (geoId) REFERENCES geo(id)
) COMMENT = 'Datos de direccion de Usuario';


CREATE TABLE company (
    id INT AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    catchPhrase VARCHAR(255) NOT NULL,
    bs VARCHAR(255) NOT NULL,

    CONSTRAINT pk_company PRIMARY KEY (id)
) COMMENT = 'Datos de la compania de Usuario';


CREATE TABLE users (
    id INT AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    username VARCHAR(25) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    phone VARCHAR(30) NOT NULL,
    website VARCHAR(255),
    addressId INT NOT NULL UNIQUE,
    companyId INT NOT NULL UNIQUE,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT fk_users_address FOREIGN KEY (addressId) REFERENCES address(id),
    CONSTRAINT fk_users_company FOREIGN KEY (companyId) REFERENCES company(id)
) COMMENT = 'Datos de usuarios de JSONPlaceholder';


CREATE TABLE posts (
    id INT AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    body TEXT NOT NULL,
    userId INT NOT NULL,

    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_user FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Datos de albumes de POST realizados por un usuario';


CREATE TABLE comments (
    id INT AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) NOT NULL,
    body TEXT NOT NULL,
    postId INT NOT NULL,

    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_commments_post FOREIGN KEY (postId) REFERENCES posts(id)
) COMMENT = 'Datos de comentarios';


-- DATOS DE LA TABLA TODOS
CREATE TABLE todos (
  id INT AUTO_INCREMENT,
  title VARCHAR(250) NOT NULL,
  completed BOOLEAN
  userId INT NOT NULL UNIQUE,

  CONSTRAINT pk_todos PRIMARY KEY(id),
  CONSTRAINT fk_todos_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Datos de la Tabla TO DOS';


CREATE TABLE albums (
    id INT AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    userId INT NOT NULL,

    CONSTRAINT pk_albums PRIMARY KEY (id),
    CONSTRAINT fk_albums_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Datos de albumes de fotos (PHOTOS)';


CREATE TABLE photos (
    id INT AUTO_INCREMENT,
    title VARCHAR(250) NOT NULL,
    url VARCHAR(2083) NOT NULL,
    thumbnailUrl VARCHAR(2083) NOT NULL,
    albumId INT NOT NULL,

    CONSTRAINT pk_photos PRIMARY KEY(id),
    CONSTRAINT fk_photos_album FOREIGN KEY(albumId) REFERENCES album(id)
) COMMENT = 'Tabla de Fotos con referencia a Albumes';




-- Hacer en base a JsonPlaceHolders
{
    "id": 1,
    "name": "Leanne Graham",
    "username": "Bret",
    "email": "Sincere@april.biz",
    "address": {
      "street": "Kulas Light",
      "suite": "Apt. 556",
      "city": "Gwenborough",
      "zipcode": "92998-3874",
      "geo": {
        "lat": "-37.3159",
        "lng": "81.1496"
      }
    },
    "phone": "1-770-736-8031 x56442",
    "website": "hildegard.org",
    "company": {
      "name": "Romaguera-Crona",
      "catchPhrase": "Multi-layered client-server neural-net",
      "bs": "harness real-time e-markets"
    }