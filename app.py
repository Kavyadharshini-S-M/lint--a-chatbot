import streamlit as st
import ollama
from main import create_custom_model, MODEL_NAME

# Page configuration
st.set_page_config(
    page_title="Lint - Daily Decision Companion",
    page_icon="🤖",
    layout="centered"
)

# Initialize custom model on first run
if "model_created" not in st.session_state:
    with st.spinner("Initializing Decision Companion..."):
        if create_custom_model():
            st.session_state.model_created = True
        else:
            st.error("Failed to create custom model. Please check Modelfile.")
            st.stop()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Header
st.title("Lint")
st.markdown("I help you weigh options and find clarity. what's on your mind?")

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# React to user input
if prompt := st.chat_input("What decision are you facing today?"):
    # Display user message in chat message container
    st.chat_message("user").markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        message_placeholder = st.empty()
        full_response = ""
        
        try:
            # Prepare context for the model (optional: limit history)
            model_messages = [
                {"role": m["role"], "content": m["content"]}
                for m in st.session_state.messages[-10:] # Keep last 10
            ]
            
            # Stream response
            stream = ollama.chat(
                model=MODEL_NAME,
                messages=model_messages,
                stream=True
            )
            
            for chunk in stream:
                content = chunk['message']['content']
                full_response += content
                message_placeholder.markdown(full_response + "▌")
            
            message_placeholder.markdown(full_response)
        
        except Exception as e:
            st.error(f"An error occurred: {e}")
            full_response = "I'm having trouble thinking right now. Please try again."

    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": full_response})
