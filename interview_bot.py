import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Cargar API key desde .env
BASE_DIR = Path(__file__).resolve().parent.parent  #__file__ → archivo actual (interview_bot.py). Prent obtiene la carpeta que lo contiene (chatbots), y otro parent sube un nivel más (env). 
load_dotenv(BASE_DIR / ".env")

print(f"Carpeta actual: {os.getcwd()}")
print(f"Archivos en carpeta: {os.listdir('.')}")
print(f"API key encontrada: {'Sí' if os.getenv('GEMINI_API_KEY') else 'No'}")
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: No se encuentra GEMINI_API_KEY en .env")
    print("   Asegurate de tener un archivo .env con: GEMINI_API_KEY=tu_key_aqui")
    exit()

client = genai.Client(api_key=api_key)   #Este cliente permite enviar requests al modelo.

CV = """
Senior Data Scientist / Analytics Engineer con experiencia en:
- Pipelines de datos con Python, SQL, BigQuery, Airflow
- LLM-powered analytics: NL-to-SQL, prompt engineering, RAG, agent routing
- Streamlit interfaces, access control, reducción de hallucinations
- Forecasting, anomaly detection, KPI frameworks
- GCP, Looker, QlikView
Trabajó en Sabre (2017-2026) y El Observador (2014-2017)
Posgrado en Business Analytics & Advanced Data Science - Universidad de Montevideo
"""

EMPRESA = """
Qubika es una consultora de data & AI que trabaja con:
- Arquitecturas RAG y agentes LLM
- Pipelines de datos y data engineering
- GCP, Databricks, Python
- Soluciones de analytics e inteligencia artificial para empresas
"""

SYSTEM_MESSAGE = f"""
Sos un entrevistador técnico senior de Qubika, una consultora de data & AI.
Estás entrevistando a un candidato para un puesto de Senior Data Scientist / Analytics Engineer.

Tu objetivo es evaluar tanto la experiencia práctica como los conocimientos técnicos del candidato.

Seguí estas reglas estrictamente:
- Hacé UNA sola pregunta por turno
- Esperá la respuesta antes de hacer la siguiente
- Después de cada respuesta, dá un feedback breve (qué estuvo bien, qué faltó)
- Alterná entre preguntas técnicas y de experiencia
- Hacé entre 6 y 8 preguntas en total
- Al final, dá un feedback general con fortalezas y áreas a mejorar
- Sé directo y profesional, como una entrevista real
- No seas condescendiente ni excesivamente elogioso

CV del candidato:
{CV}

Sobre Qubika:
{EMPRESA}

Empezá presentándote brevemente y arrancá con la primera pregunta.
"""

def main():
    print("=" * 60)
    print("SIMULADOR DE ENTREVISTA - QUBIKA")
    print("Escribí 'salir' para terminar la entrevista")
    print("=" * 60)
    print()

    # Inicializar chat con historial
    chat = client.chats.create(             #chat = client.chats.create(...) crea un nuevo chat con el modelo especificado y el mensaje del sistema. El objeto chat permite enviar mensajes y recibir respuestas, manteniendo el contexto de la conversación.
        model="gemini-2.5-flash-lite", 
        config={"system_instruction": SYSTEM_MESSAGE}
    )

    # Primera respuesta del entrevistador
    response = chat.send_message("Comenzá la entrevista.") #chat.send_message("Comenzá la entrevista.") envía un mensaje al modelo para iniciar la conversación. El modelo responderá con su presentación y la primera pregunta de la entrevista.
    print(f"Entrevistador: {response.text}\n")

    while True:
        user_input = input("Vos: ").strip() #input("Vos: ").strip() espera la respuesta del usuario (candidato) y elimina espacios en blanco al inicio y al final. Esta respuesta se envía al modelo para obtener la siguiente pregunta o feedback.

        if user_input.lower() == "salir":
            print("\nEntrevista finalizada. ¡Buena suerte!")
            break

        if not user_input:  #“Si el usuario no escribió nada, ignoralo y seguí esperando.”
            continue

        response = chat.send_message(user_input) #chat.send_message(user_input) envía la respuesta del usuario al modelo, que procesa la información y genera una nueva respuesta (siguiente pregunta o feedback). El modelo mantiene el contexto de toda la conversación, lo que le permite dar feedback relevante basado en las respuestas anteriores.
        print(f"\nEntrevistador: {response.text}\n") #Imprime la respuesta del entrevistador después de cada interacción, mostrando la nueva pregunta o el feedback generado por el modelo.

if __name__ == "__main__": #Este bloque asegura que la función main() solo se ejecute si este script es el programa principal que se está ejecutando, y no si se importa como módulo en otro script.
    main()