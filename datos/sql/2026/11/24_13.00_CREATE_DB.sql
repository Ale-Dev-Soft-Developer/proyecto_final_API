CREATE DATABASE proyecto_api;
USE proyecto_api;

-- 1. GEO
CREATE TABLE geo (
    id INT AUTO_INCREMENT,
    lat DECIMAL(8,6) NOT NULL,
    lng DECIMAL(9,6) NOT NULL,
    CONSTRAINT pk_geo PRIMARY KEY (id)
) COMMENT = 'Datos de ubicacion, latitud y longitud';

-- 2. ADDRESS
CREATE TABLE address (
    id INT AUTO_INCREMENT,
    street VARCHAR(100) NOT NULL,
    suite VARCHAR(50) NOT NULL,
    city VARCHAR(50) NOT NULL,
    zipcode VARCHAR(20) NOT NULL,
    geoId INT NOT NULL UNIQUE,
    CONSTRAINT pk_address PRIMARY KEY (id),
    CONSTRAINT fk_address_geo FOREIGN KEY (geoId) REFERENCES geo(id)
) COMMENT = 'Datos de direccion de Usuario';

-- 3. COMPANY
CREATE TABLE company (
    id INT AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    catchPhrase VARCHAR(255) NOT NULL,
    bs VARCHAR(255) NOT NULL,
    CONSTRAINT pk_company PRIMARY KEY (id)
) COMMENT = 'Datos de la compania de Usuario';

-- 4. USERS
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

-- 5. POSTS
CREATE TABLE posts (
    id INT AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    body TEXT NOT NULL,
    userId INT NOT NULL,
    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Posts realizados por un usuario';

-- 6. COMMENTS
CREATE TABLE comments (
    id INT AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(100) NOT NULL,
    body TEXT NOT NULL,
    postId INT NOT NULL,
    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_comments_posts FOREIGN KEY (postId) REFERENCES posts(id)
) COMMENT = 'Comentarios de un post';

-- 7. TODOS
CREATE TABLE todos (
    id INT AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT FALSE,
    userId INT NOT NULL,
    CONSTRAINT pk_todos PRIMARY KEY (id),
    CONSTRAINT fk_todos_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Tareas de un usuario';

-- 8. ALBUMS
CREATE TABLE albums (
    id INT AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    userId INT NOT NULL,
    CONSTRAINT pk_albums PRIMARY KEY (id),
    CONSTRAINT fk_albums_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Albumes de fotos de un usuario';

-- 9. PHOTOS
CREATE TABLE photos (
    id INT AUTO_INCREMENT,
    title VARCHAR(255) NOT NULL,
    url VARCHAR(2083) NOT NULL,
    thumbnailUrl VARCHAR(2083) NOT NULL,
    albumId INT NOT NULL,
    CONSTRAINT pk_photos PRIMARY KEY (id),
    CONSTRAINT fk_photos_albums FOREIGN KEY (albumId) REFERENCES albums(id)
) COMMENT = 'Fotos con referencia a Albumes';