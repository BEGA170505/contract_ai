#!/bin/bash
# Script para generar un certificado autofirmado para pruebas locales/VPS

# Crear la carpeta ssl si no existe
mkdir -p nginx/ssl

# Generar certificado y clave privada válidos por 365 días
openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
    -keyout nginx/ssl/nginx-selfsigned.key \
    -out nginx/ssl/nginx-selfsigned.crt \
    -subj "/C=MX/ST=Estado/L=Ciudad/O=Organizacion/OU=IT/CN=localhost"

echo "Certificados SSL generados exitosamente en nginx/ssl/"
