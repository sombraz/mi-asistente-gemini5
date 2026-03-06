import streamlit as st
from google import genai

# --- CONFIGURACIÓN ---
# REEMPLAZA LO QUE ESTÁ ENTRE COMILLAS CON TU CLAVE DE GOOGLE AI STUDIO
MI_API_KEY = "AIzaSyD1qhuK2u-SJHXkR54-eJ1d0cmLII35dQ0"

# Conectamos con el servidor de Google
client = genai.Client(api_key=MI_API_KEY)

# --- DISEÑO DE LA PÁGINA ---
st.set_page_config(page_title="Mi Chatbot Inteligente", page_icon="🤖")
st.title("🤖 Mi Aplicación Gemini")
st.info("Escribe un mensaje abajo para empezar a chatear.")

# Creamos un "baúl" para guardar los mensajes y que no se borren al recargar
if "messages" not in st.session_state:
    st.session_state.messages = []

# Dibujamos en la pantalla los mensajes que ya existen en el "baúl"
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# --- LÓGICA DEL CHAT ---
# Cuando el usuario escribe algo en el cuadro de texto...
if prompt := st.chat_input("¿En qué puedo ayudarte hoy?"):
    
    # 1. Guardamos lo que tú escribiste
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. Le pedimos la respuesta a la Inteligencia Artificial
    with st.chat_message("assistant"):
        try:
            # USAMOS EL MODELO 2.0 FLASH (El más rápido y moderno)
            response = client.models.generate_content(
                model="gemini-2.0-flash", 
                contents=prompt
            )
            
            respuesta_texto = response.text
            st.markdown(respuesta_texto)
            
            # 3. Guardamos la respuesta de la IA en el "baúl"
            st.session_state.messages.append({"role": "assistant", "content": respuesta_texto})
            
        except Exception as e:
            # Si algo sale mal, aquí nos dirá exactamente qué es
            st.error(f"Ups, hubo un problema: {e}")