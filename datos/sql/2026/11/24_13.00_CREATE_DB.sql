CREATE DATABASE proyecto_api;
USE proyecto_api;

CREATE TABLE geo (
    id INT AUTO_INCREMENT,
    lat DECIMAL(8,6) NOT NULL,
    lng DECIMAL(9,6) NOT NULL,

    CONSTRAINT pk_geo PRIMARY KEY (id)
) COMMENT = 'Datos de ubicacion, latitud y longitud';

CREATE TABLE address (
    id INT AUTO_INCREMENT,
    street VARCHAR(255) NOT NULL,
    suite VARCHAR(255) NOT NULL,
    city VARCHAR(255) NOT NULL,
    zipcode VARCHAR(255) NOT NULL,
    geo_id INT UNIQUE,

    CONSTRAINT pk_address PRIMARY KEY (id),
    CONSTRAINT fk_address_geo FOREIGN KEY (geo_id) REFERENCES geo(id)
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
    email VARCHAR(255) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    website VARCHAR(255),
    address_id INT UNIQUE,
    company_id INT UNIQUE,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT fk_users_address FOREIGN KEY (address_id) REFERENCES address(id),
    CONSTRAINT fk_users_company FOREIGN KEY (company_id) REFERENCES company(id)
) COMMENT = 'Datos de usuarios de JSONPlaceholder';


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