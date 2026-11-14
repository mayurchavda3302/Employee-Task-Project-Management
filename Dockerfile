FROM php:8.3-cli-alpine

RUN apk add --no-cache \
    git \
    curl \
    unzip \
    libzip-dev \
    openssl-dev \
    $PHPIZE_DEPS \
    && pecl install mongodb \
    && docker-php-ext-enable mongodb \
    && docker-php-ext-install bcmath pdo pcntl \
    && apk del $PHPIZE_DEPS \
    && rm -rf /tmp/pear

COPY --from=composer:latest /usr/bin/composer /usr/bin/composer

WORKDIR /var/www/html

EXPOSE 8000

CMD ["sh", "-c", "composer install --no-interaction && php artisan key:generate --force && php artisan db:seed --force && php artisan serve --host=0.0.0.0 --port=8000"]
