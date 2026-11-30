CREATE USER 'proyecto_api'@'localhost' IDENTIFIED BY 'nuevacontra123';

GRANT ALL PRIVILEGES ON proyecto_api.* TO 'proyecto_api'@'localhost';

FLASH PRIVILEGES;