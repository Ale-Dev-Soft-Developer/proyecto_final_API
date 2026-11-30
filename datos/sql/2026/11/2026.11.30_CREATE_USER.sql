-- Plantilla: reemplaza TU_PASSWORD por tu contraseña antes de ejecutar.
-- La versión con la contraseña real va en auxiliares/privado/ (ignorada por Git).
CREATE USER 'proyecto_api'@'localhost' IDENTIFIED BY 'TU_PASSWORD';

GRANT ALL PRIVILEGES ON proyecto_api.* TO 'proyecto_api'@'localhost';

FLUSH PRIVILEGES;
