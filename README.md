### 🤖 Chatbot QuickBite - Rasa
- Un chatbot inteligente para restaurante desarrollado con Rasa que permite a los clientes realizar pedidos, consultar el menú y obtener información del establecimiento.

## 📋 Prerrequisitos
- Python 3.10 ([Descargar aquí](https://www.python.org/downloads/))

## Documentación del proyecto: 
- Rasa en la tienda de Django.pdf (https://drive.google.com/drive/folders/1JhG0_Sg0rIYp4wZb9orm73o4HbN-Y2Ut)

## 🚀 Instalación y Configuración
1. Crear y activar entorno virtual
### # Crear entorno virtual
py -3.10 -m venv rasa_env

# Activar entorno virtual (Windows)
rasa_env\Scripts\activate

# Para Linux/Mac:
# source rasa_env/bin/activate


## 2. Actualizar pip e instalar dependencias
# Actualizar pip
pip install --upgrade pip

# Instalar Rasa
pip install rasa



## 🎯 Uso del Chatbot
- Entrenar el modelo
# Entrenar el modelo (tomará los cambios más recientes)
rasa train

# Inicializar desde cero (opcional)
rasa init


# Ejecutar el chatbot
# Iniciar shell de conversación
rasa shell

# Ejecutar primero la tienda web y luego ejecutar rasa el comando de abajo

# Ejecutar el chatbot entorno de produccion/server

## Arquitectura obligatoria de Rasa:
# Terminal 1 - Servidor de Acciones:
- Para ejecutar ya terminado en el server sería esta intruccióN:
- rasa run actions

# Terminal 2 - Servidor Principal de Rasa:
1. rasa run -m models --enable-api --cors "*" --debug --endpoints endpoints.yml


## 💬 Ejemplos de Interacción


# Saludos
- "Hola"
- "Buenos días"
- "¿Cómo estás?"

# Consultar menú
- "Quiero ver el menú"
- "¿Qué hamburguesas tienen?"

# "Muéstrame las promociones"
### Información del restaurante
- "¿A qué hora abren?"
- "¿Tienen delivery?"
- "¿Cuáles son sus promociones?"

## Realizar pedidos
- "Quiero hacer un pedido"
- "Me gustaría ordenar"

## Despedida
- "Adiós"
- "Gracias, hasta luego"

# ⚡ Comandos Útiles
- Para salir del chat: Escribe /stop o presiona Ctrl + C
- Reiniciar conversación: /restart
- Ver historial: /history


### 📁 Estructura del Proyecto

- project/
- ├── actions/          # Acciones personalizadas
- ├── data/            # Datos de entrenamiento
- ├── models/          # Modelos entrenados
- ├── tests/           # Tests del chatbot
- └── config.yml       # Configuración de Rasa


# 🔄 Flujo de Desarrollo
- Realizar cambios en los archivos de entrenamiento
- Ejecutar rasa train para actualizar el modelo
- Probar con rasa shell
- Repetir según sea necesario

## Nota: 
- Asegúrate de tener el entorno virtual activado antes de ejecutar cualquier comando de Rasa.
