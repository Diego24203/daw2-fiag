import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Cargar las variables de entorno desde el archivo .env
load_dotenv()

# 2. Obtener la clave de la API
groq_api_key = os.getenv("GROQ_API_KEY")

# 3. Instanciar el cliente
client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=groq_api_key
)

# 4. Enviar la petición a la API
response = client.chat.completions.create(
    model="openai/gpt-oss-120b", 
    stream=True,
    messages=[
        {"role": "user", "content": "Escribe un cuento corto sobre un programador y su patito de goma."}
    ]
)

# 5. Mostrar la respuesta
print("Respuesta en Streaming:\n")

# Iteramos sobre cada fragmento (chunk) que llega del servidor
for chunk in response:
    # Verificamos si el fragmento contiene texto
    contenido = chunk.choices[0].delta.content
    if contenido is not None:
        # flush=True obliga a la terminal a pintar el texto sin esperar al salto de línea
        print(contenido, end="", flush=True)

print("\n\n--- Fin de la transmisión ---")

while True:
    mensaje = input("\nTú: ").strip()

    if mensaje.lower() == "salir":
        print("¡Hasta luego!")
        break

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        stream=True,
        messages=[{"role": "user", "content": mensaje}]
    )

    print("IA: ", end="", flush=True)

    for chunk in response:
        contenido = chunk.choices[0].delta.content
        if contenido:
            print(contenido, end="", flush=True)

    print()

