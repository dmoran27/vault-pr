#!/bin/bash

# Si no existe la carpeta vendor, instalar dependencias
if [ ! -d "/var/www/html/vendor" ]; then
    echo "Carpeta vendor no encontrada. Instalando dependencias..."
    composer install --no-interaction --optimize-autoloader --no-scripts
fi

# Si no existe el .env, copiarlo del example
if [ ! -f "/var/www/html/.env" ]; then
    echo "Archivo .env no encontrado. Creando uno básico..."
    cp .env.example .env
    php artisan key:generate
fi

# Ejecutar el comando principal (php-fpm)
exec "$@"