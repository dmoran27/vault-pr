# VaultPR

**Intelligent CrossFit PR & WOD Management System** *Sistema de gestión de PRs y WODs de CrossFit con OCR inteligente.*

VaultPR es una plataforma diseñada para atletas y boxes de CrossFit, centrada en la automatización del seguimiento de marcas personales (PRs) mediante el uso de Visión Artificial (OCR). El sistema permite digitalizar pizarras de entrenamiento para extraer resultados de WODs de forma automática y centralizada.


## Arquitectura del Sistema (Stack)

Diseñado bajo una arquitectura de microservicios desacoplados para optimizar el consumo de recursos (ideal para despliegues en VPS con 4GB de RAM).

* **Core Backend:** Laravel 13 (PHP 8.5) + Filament (Backoffice).
* **Frontend:** React.
* **AI Microservice:** Python 3.12 (FastAPI + Tesseract/EasyOCR).
* **Database:** PostgreSQL 16.
* **Infraestructura:** Docker, Nginx como Reverse Proxy y Redis para colas de procesamiento asíncrono.


## Estructura del Proyecto

```text
vaultpr/
├── services/
│   ├── backend/         # Laravel Core API & Admin Panel
│   ├── frontend/        # React Application
│   └── ai-service/      # Python OCR Microservice
├── docker/              # Dockerfiles y configuraciones por servicio
│   ├── php/             # Imagen custom PHP 8.5-fpm (dmoran user)
│   ├── ai/              # Imagen optimizada Python-slim
│   └── nginx/           # Configuración de virtual hosts
├── .env.example         # Template de variables de entorno
└── docker-compose.yml   # Orquestador del stack completo
``` 


## Flujo de Datos

```mermaid
graph TD
    %% Definición de Nodos
    User((Atleta / Coach))
    
    subgraph "Infraestructura Docker"
        Nginx[Nginx Reverse Proxy]
        
        subgraph "Backend Stack"
            Laravel[Laravel 13 API]
            Postgres[(PostgreSQL 16)]
            Redis[(Redis Queue)]
        end
        
        subgraph "AI Cluster"
            FastAPI[FastAPI Service]
            Tesseract[[OCR Engine]]
        end
    end

    %% Flujo de Datos
    User -->|Sube foto de WOD| Nginx
    Nginx --> Laravel
    Laravel -->|Dispatch Job| Redis
    Redis -->|Procesa imagen| Laravel
    Laravel -->|HTTP POST Image| FastAPI
    FastAPI -->|Análisis| Tesseract
    Tesseract -->|Extract Text| FastAPI
    FastAPI -->|JSON Data| Laravel
    Laravel -->|Persistencia| Postgres
    Laravel -.->|Notificación Push| User
``` 


## Instalación rápida

El proyecto cuenta con un sistema de auto-inicialización mediante **Entrypoints** en Docker para simplificar el despliegue.

### 1. Clonar el repositorio
```bash
git clone git@github.com:dmoran27/vault-pr.git
cd vaultpr
``` 

### 2. Configurar entorno:
```bash
cp .env.example .env
cp services/backend/.env.example services/backend/.env
``` 

### Levantar el Stack:
```bash
docker-compose up -d --build
``` 

### Configuración Automática del Backend
```bash
docker compose exec app sh -c "composer install && php artisan key:generate && php artisan migrate --seed && php artisan filament:install --panels"
```

### Crear Usuario administrador 
```bash
docker compose exec app php artisan make:filament-user
```

## Troubleshooting Comunes

### Permisos de Escritura
Si Docker no puede escribir en los logs o caché:

```bash
sudo chmod -R 775 backend/storage backend/bootstrap/cache
```

### Relation "sessions" does not exist
Este error ocurre porque Laravel intenta usar la DB para sesiones antes de migrar.
Solución: Asegúrate de que el php artisan migrate se ejecutó correctamente. Si el error persiste en el primer arranque, cambia temporalmente SESSION_DRIVER=file en el .env.

### Hot Reload (HMR) en React no funciona
Si los cambios en el frontend no se ven reflejados, verifica que en el vite.config.ts el clientPort coincida con el puerto de Nginx:

```json
hmr: { clientPort: 8081 }
```

## Lógica de Ingeniería: ¿Por qué microservicios?

A diferencia de una arquitectura monolítica, VaultPR separa el procesamiento de imágenes del flujo principal de la aplicación:

**Aislamiento de Recursos**: El procesamiento OCR es intensivo en CPU/RAM. Al estar en un contenedor Python independiente, evitamos que un alto tráfico de imágenes ralentice la API principal en PHP.

**Escalabilidad**: El servicio de IA puede escalar horizontalmente sin necesidad de duplicar el backend de Laravel.

**Interoperabilidad**: Laravel se comunica con el AI Service mediante un bus de eventos (Redis) y peticiones HTTP internas asíncronas.
