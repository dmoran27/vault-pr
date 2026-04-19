# ---- BASE ----
# Actualizamos a PHP 8.5 (basado en alpine para ligereza)
FROM php:8.5-fpm-alpine AS base

ENV COMPOSER_MEMORY_LIMIT=-1
WORKDIR /var/www/html

# Instalador de extensiones (herramienta indispensable)
COPY --from=mlocati/php-extension-installer /usr/bin/install-php-extensions /usr/local/bin/

# 1. Dependencias de sistema
RUN apk add --no-cache \
    bash \
    git \
    curl \
    libpng \
    libzip \
    libpq \
    icu-libs \
    shadow \
    dos2unix \
    nodejs \
    npm

# 2. Extensiones para VaultPR 
RUN install-php-extensions \
    opcache \
    pdo_pgsql \
    pgsql \
    gd \
    intl \
    zip \
    bcmath \
    pcntl \
    redis

# 3. Composer
COPY --from=composer:latest /usr/bin/composer /usr/bin/composer

# 4. Usuario 
ARG UID=1000
ARG GID=1000
RUN groupadd -g $GID dmoran && useradd -u $UID -g dmoran -m -s /bin/bash dmoran

# Copiar configuraciones de PHP
COPY ./docker/php/custom.ini /usr/local/etc/php/conf.d/custom.ini
COPY ./docker/php/opcache.ini /usr/local/etc/php/conf.d/opcache.ini
COPY ./docker/php/entrypoint.sh /usr/local/bin/entrypoint.sh
RUN chmod +x /usr/local/bin/entrypoint.sh

USER dmoran
# El puerto interno de PHP-FPM siempre es 9000
EXPOSE 9000
ENTRYPOINT ["entrypoint.sh"]
CMD ["php-fpm"]