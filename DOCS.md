Interview Bot (Gemini) --- Documentación completa

Qué es: un bot de entrevista técnica que corre en consola (CLI) y usa un
modelo de Google Gemini.

Qué hace: te entrevista (una pregunta por turno), te da feedback breve y
mantiene el hilo de la conversación hasta que escribís salir.

1\) Estructura de carpetas (caso real)

El proyecto quedó así:

env/

│

├── .env

├── my_env/ (entorno virtual)

└── chatbots/

  interview_bot.py

El archivo .env está en env/.env

El script interview_bot.py está en env/chatbots/interview_bot.py

2\) Requisitos

Python 3.10+ (vos usás 3.12)

Internet

API Key de Gemini

Paquetes:

python-dotenv

google-genai

3\) Setup desde cero

3.1 Crear y activar entorno virtual

Dentro de env:

python -m venv my_env

.\\my_env\\Scripts\\Activate.ps1

Vas a ver (my_env) al inicio de la terminal.

3.2 Instalar dependencias

pip install python-dotenv google-genai

4\) Obtener la API Key de Gemini

4.1 Generar key en AI Studio

Ir a: <https://aistudio.google.com/api-keys>

Click en Create API key

Copiar el valor generado (ejemplo: AIzaSy\...)

4.2 Guardarla en .env

Crear archivo:

env/.env

Contenido:

GEMINI_API_KEY=TU_API_KEY_AQUI

5\) Problema real que apareció: encoding BOM (Windows)

Qué pasó (explicación simple)

En Windows, algunos editores guardan archivos con un marcador invisible
llamado BOM (Byte Order Mark).

Ese marcador hace que la variable se lea así:

\<BOM\>GEMINI_API_KEY

en vez de:

GEMINI_API_KEY

Entonces:

os.getenv(\"GEMINI_API_KEY\")

devuelve None porque Python cree que el nombre es distinto.

Síntoma

El script mostraba:

API key encontrada: No

Solución

Recrear el archivo .env sin BOM (ASCII o UTF-8 sin BOM).

Visualmente el archivo se ve igual, por eso es difícil de detectar.

6\) Código final

(interview_bot.py dentro de chatbots)

Como .env está en la carpeta padre (env), la ruta correcta es parent.parent.

7\) Explicación paso a paso (junior-friendly)

7.1 Imports

os: leer variables de entorno y debug

Path: manejo seguro de rutas

load_dotenv: cargar variables desde .env

genai: SDK oficial de Gemini

7.2 Cargar .env

BASE_DIR = Path(file).resolve().parent.parent

load_dotenv(BASE_DIR / \".env\")

Qué significa:

file = archivo actual

.parent = carpeta donde está el script

Esto funciona si .env está junto al script.

Pero en tu estructura real:

env/.env

env/chatbots/interview_bot.py

la forma correcta sería:

BASE_DIR = Path(file).resolve().parent.parent

load_dotenv(BASE_DIR / \".env\")

Porque:

parent = chatbots

parent.parent = env

7.3 Leer API key

api_key = os.getenv(\"GEMINI_API_KEY\")

si existe → devuelve string

si no existe → devuelve None

Luego:

if not api_key:

exit()

Esto evita errores posteriores.

7.4 Crear el cliente (conectarse a Gemini)

client = genai.Client(api_key=api_key)

Pensalo como:

"el objeto que sabe hablar con la API".

7.5 SYSTEM_MESSAGE (prompt principal)

Define el comportamiento del entrevistador:

una pregunta por turno

feedback breve

alternar técnica y experiencia

6--8 preguntas

feedback final

8\) La parte más importante: el objeto chat

8.1 Qué es chat

Cuando hacés:

chat = client.chats.create(

model=\"gemini-2.5-flash-lite\",

config={\"system_instruction\": SYSTEM_MESSAGE}

)

estás creando un objeto de conversación.

Pensalo así:

el modelo = el cerebro

el chat = la sesión viva

dentro del chat se guarda el historial.

8.2 Qué significa historial

Ejemplo de historial:

System: reglas del entrevistador

User: comenzá la entrevista

Assistant: primera pregunta

User: respuesta

Assistant: feedback + siguiente pregunta

El modelo necesita ese historial para mantener contexto.

8.3 Qué hace chat.send_message()

Cuando hacés:

response = chat.send_message(\"texto\")

internamente ocurre algo parecido a:

agrega tu mensaje al historial (append)

envía todo el historial al modelo

recibe respuesta

agrega la respuesta al historial (append)

devuelve el resultado

✔️ Sí: tu idea es correcta.

chat.send_message() funciona como un append automático del historial.

Vos NO necesitás manejarlo manualmente.

8.4 Qué devuelve

Devuelve un objeto response.

El texto está en:

response.text

9\) Diferencia con OpenAI (muy importante)

Gemini (client.chats.create)

el SDK maneja el historial automáticamente

no hacés append manual.

Ventaja: más simple.

OpenAI (forma clásica)

Normalmente hacés algo así:

context = \[{\"role\":\"system\",\"content\":system_message}\]

context.append({\"role\":\"user\",\"content\":user_input})

context.append({\"role\":\"assistant\",\"content\":assistant_message})

Ahí sí:

vos manejás el historial manualmente.

Ventaja: control total.

10\) Loop while True

while True:

significa:

seguir hasta que el usuario diga salir.

Salir:

if user_input.lower() == \"salir\":

break

¿Es óptimo?

Para práctica: sí.

Para bots largos:

historial crece

más tokens

más costo

puede degradar calidad.

Soluciones reales:

limitar turnos

reiniciar chat

resumir historial.

11\) Selección del modelo

Error que apareció:

429 RESOURCE_EXHAUSTED

Significa:

modelo sin cuota free tier

o límite agotado.

Cómo se eligió:

AI Studio → Rate limits

Regla:

límites 0 → no usable

límites \> 0 → usable.

Modelo final:

gemini-2.5-flash-lite

12\) Cómo ejecutar

Desde env:

.\\my_env\\Scripts\\Activate.ps1

python .\\chatbots\\interview_bot.py

13\) Troubleshooting

\(A\) No API_KEY or ADC found

.env mal cargado

nombre incorrecto

BOM encoding

Solución:

recrear .env y verificar con prints.

\(B\) 429 RESOURCE_EXHAUSTED

modelo sin cuota

Solución:

usar modelo con límites \> 0.

\(C\) Funciona desde una carpeta pero no desde otra

Causa:

load_dotenv busca .env en otra ruta.

Solución:

usar Path(file) correctamente.

14\) Recomendación final para tu estructura

Como:

.env → env/.env

script → env/chatbots/

usar:

BASE_DIR = Path(file).resolve().parent.parent

load_dotenv(BASE_DIR / \".env\")

15\) Próximos upgrades recomendados

cortar automáticamente en 6--8 preguntas

guardar transcript en archivo

resumir contexto largo

logging y manejo de errores.

Con esto ya tenés un bot stateful real:

API key

entorno virtual

system prompt

historial automático

conversación continua.
