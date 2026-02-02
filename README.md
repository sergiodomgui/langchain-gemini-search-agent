# LangChain Gemini Search Agent

Sistema inteligente de agente AI que combina la potencia de Google Gemini, LangChain y búsqueda web en tiempo real mediante DuckDuckGo para proporcionar respuestas contextuales y actualizadas.

## Descripción

Este proyecto implementa un agente de inteligencia artificial avanzado capaz de:
- Responder preguntas utilizando el modelo Google Gemini 2.5 Flash
- Realizar búsquedas web en tiempo real con DuckDuckGo
- Mantener historial de conversaciones
- Procesar consultas con contexto adicional
- Integrar múltiples fuentes de información para generar respuestas precisas

## Características

- **Integración con Google Gemini**: Utiliza el modelo gemini-2.5-flash para generación de respuestas inteligentes
- **Búsqueda Web en Tiempo Real**: Integración con DuckDuckGo para obtener información actualizada
- **Gestión de Conversaciones**: Mantiene historial de interacciones usuario-asistente
- **Procesamiento Contextual**: Capacidad de procesar preguntas con contexto adicional
- **Arquitectura Modular**: Código organizado y fácil de extender
- **Configuración Segura**: Variables de entorno para proteger credenciales

## Requisitos Previos

- Python 3.8 o superior
- Cuenta de Google Cloud con acceso a la API de Gemini
- Conexión a Internet para búsquedas web

## Instalación

1. Clonar el repositorio:
```bash
git clone <url-del-repositorio>
cd langchain-gemini-search-agent
```

2. Crear y activar un entorno virtual:
```bash
python -m venv venv

# En Windows
venv\Scripts\activate

# En Linux/Mac
source venv/bin/activate
```

3. Instalar las dependencias:
```bash
pip install -r requirements.txt
```

## Configuración

1. Crear un archivo `.env` en el directorio raíz del proyecto:
```bash
touch .env
```

2. Agregar tu API key de Google Gemini al archivo `.env`:
```
GEMINI_API_KEY=tu_api_key_aqui
```

Para obtener una API key de Google Gemini:
- Visita [Google AI Studio](https://makersuite.google.com/app/apikey)
- Inicia sesión con tu cuenta de Google
- Genera una nueva API key
- Copia la key y agrégala al archivo `.env`

## Uso

Ejecutar el script principal:
```bash
python index.py
```

El programa ejecutará dos pruebas de demostración:
1. **Test 1**: Consulta geográfica sobre la ubicación de Paterna en España
2. **Test 2**: Búsqueda web de información deportiva actualizada sobre La Liga

### Uso Programático

Puedes utilizar la clase `GeminiAIEngine` en tus propios scripts:

```python
from gemini import GeminiAIEngine
from langchain_community.tools import DuckDuckGoSearchResults

# Inicializar el motor AI
ai_engine = GeminiAIEngine()

# Realizar una consulta simple
respuesta = ai_engine.query("¿Cuál es la capital de Francia?")
print(respuesta)

# Realizar búsqueda web y consulta contextual
search_tool = DuckDuckGoSearchResults()
resultados = search_tool.run("noticias tecnología 2026")
respuesta_contextual = ai_engine.process_with_context(
    "Resume las principales tendencias tecnológicas",
    resultados
)
print(respuesta_contextual)

# Ver historial de conversación
historial = ai_engine.get_history()
print(f"Total de interacciones: {len(historial)}")

# Limpiar historial
ai_engine.clear_history()
```

## Estructura del Proyecto

```
langchain-gemini-search-agent/
│
├── gemini.py              # Motor AI con integración Google Gemini
├── index.py               # Script principal con ejemplos de uso
├── requirements.txt       # Dependencias del proyecto
├── .env                   # Variables de entorno (no incluido en git)
├── README.md             # Documentación del proyecto
└── venv/                 # Entorno virtual (no incluido en git)
```

## Tecnologías Utilizadas

- **LangChain**: Framework para desarrollo de aplicaciones con LLMs
- **Google Gemini**: Modelo de lenguaje de última generación
- **DuckDuckGo Search**: Motor de búsqueda para información en tiempo real
- **Python-dotenv**: Gestión de variables de entorno
- **Requests**: Librería para realizar peticiones HTTP

## Dependencias Principales

```
python-dotenv>=1.0.0
langchain>=0.3.0
langchain-community>=0.3.0
langchain-google-genai>=2.0.0
duckduckgo-search>=8.0.0
google-generativeai>=0.8.0
requests>=2.32.0
```

## Solución de Problemas

### Error: "GEMINI_API_KEY not found"
- Asegúrate de haber creado el archivo `.env` en el directorio raíz
- Verifica que la variable esté correctamente escrita: `GEMINI_API_KEY=tu_key`
- No uses comillas alrededor del valor de la API key

### Error de importación de módulos
- Verifica que el entorno virtual esté activado
- Reinstala las dependencias: `pip install -r requirements.txt`

### Errores de conexión en búsquedas web
- Verifica tu conexión a Internet
- Algunos países pueden bloquear DuckDuckGo, considera usar una VPN

## Notas de Seguridad

- Nunca compartas tu API key públicamente
- Agrega `.env` a tu archivo `.gitignore`
- Considera usar límites de uso en tu cuenta de Google Cloud
- Monitorea el uso de tu API key regularmente

## Contribuciones

Las contribuciones son bienvenidas. Para cambios importantes:
1. Haz un fork del repositorio
2. Crea una rama para tu feature
3. Realiza tus cambios
4. Envía un pull request

## Licencia

Este proyecto está bajo la licencia MIT.

## Autor

Desarrollado como demostración de integración entre LangChain, Google Gemini y herramientas de búsqueda web.

## Contacto

Para preguntas, sugerencias o reportar problemas, por favor abre un issue en el repositorio.