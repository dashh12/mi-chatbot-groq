import os
from groq import Groq

# 1. Inicializamos el cliente de Groq con tu API Key
# Cambiá el texto de abajo por la clave larga que copiaste de la página de Groq
api_key_groq = "TU_API_KEY_ACA" 

client = Groq(api_key=api_key_groq)

# 2. Le hacemos una pregunta al modelo de IA
# Usamos 'llama3-8b-8192' que es uno de los modelos más rápidos y eficientes de Groq
completion = client.chat.completions.create(
    model="llama-3.1-8b-instant",
   messages=[
    {
        "role": "system", 
        "content": "Sos un asistente de ventas cordial y profesional."
    },
    {
        "role": "user", 
        "content": "Explicá de forma cortita qué es el Machine Learning"
    }
],
    temperature=0.7, # Controla qué tan creativa es la respuesta (0 es muy preciso, 1 es muy creativo)
)

# 3. Imprimimos la respuesta que nos devuelve la IA en la terminal
print(f"Usuario: Explicá de forma cortita qué es el Machine Learning")
print(f"Asistente: {completion.choices[0].message.content}")