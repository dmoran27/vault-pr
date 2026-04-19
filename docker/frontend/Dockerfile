# Usamos una versión estable y ligera de Node
FROM node:20-alpine

# Instalamos dependencias necesarias para algunas librerías de Node si fuera necesario
RUN apk add --no-cache libc6-compat

WORKDIR /app

# Copiamos solo los archivos de dependencias para aprovechar la caché de las capas de Docker
COPY ./services/frontend/package*.json ./

# Instalamos las dependencias
RUN npm install

# Copiamos el resto del código
COPY ./services/frontend .

# Exponemos el puerto de Vite
EXPOSE 5173

# Comando para desarrollo con acceso desde el host de Docker
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]