import streamlit as st
from laughbot import generate_response
from laughbot_vision import MultimodalLaughBot
import os
import tempfile

st.set_page_config(page_title="Nitesh's LaughBot 🤖", layout="centered")
st.title("😂 Nitesh's LaughBot - Your Sarcastic Sidekick")

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []
    
if "laughbot_vision" not in st.session_state:
    st.session_state.laughbot_vision = MultimodalLaughBot()

# Create tabs for different interaction modes
tab1, tab2 = st.tabs(["Chat Mode", "Image Mode"])

with tab1:
    # Display chat messages using Streamlit's built-in message handling
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Handle user input
    user_input = st.chat_input("Say something funny or get roasted...")
    
    if user_input:
        # Add user message to chat history and display it
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.markdown(user_input)
        
        # Convert to format expected by generate_response
        formatted_history = []
        for msg in st.session_state.messages:
            role_prefix = "User" if msg["role"] == "user" else "LaughBot"
            formatted_history.append(f"{role_prefix}: {msg['content']}")
        
        # Get bot response
        with st.chat_message("assistant"):
            with st.spinner("Laughing at your message..."):
                response = generate_response(formatted_history)
                st.markdown(response)
        
        # Add bot response to chat history
        st.session_state.messages.append({"role": "assistant", "content": response})
        
        # Auto-scroll to the bottom of the chat
        js = """
            <script>
                function scroll() {
                    var chatDiv = window.parent.document.querySelector('.stChatFloatingInputContainer');
                    chatDiv.scrollIntoView({ behavior: 'smooth' });
                }
                scroll();
            </script>
            """
        st.components.v1.html(js, height=0)

# with tab2:
#     # Image mode interface
#     st.subheader("Upload an image for a hilarious take! 🎭")
    
#     uploaded_file = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])
    
#     if uploaded_file is not None:
#         # Display the uploaded image
#         st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
        
#         # Initialize response container in session state if not exists
#         if "image_response" not in st.session_state:
#             st.session_state.image_response = {"type": None, "text": None}
#         if "processing" not in st.session_state:
#             st.session_state.processing = False

#         # Create buttons for different response types
#         col1, col2, col3 = st.columns(3)

#         # Process the image directly from memory
#         image_bytes = uploaded_file.getvalue()
        
#         def process_image(action_type, action_function):
#             st.session_state.processing = True
#             with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp_file:
#                 tmp_file.write(image_bytes)
#                 tmp_file.flush()
#                 response = action_function(tmp_file.name)
#                 try:
#                     os.unlink(tmp_file.name)
#                 except:
#                     pass
#             st.session_state.image_response = {"type": action_type, "text": response}
#             st.session_state.processing = False

#         # Button states depend on whether we're processing
#         button_disabled = st.session_state.processing
        
#         with col1:
#             if st.button("Get Comedy Take", disabled=button_disabled):
#                 with st.spinner("Analyzing image..."):
#                     process_image("Comedy Take", st.session_state.laughbot_vision.generate_comedy_response)
                    
#         with col2:
#             if st.button("Generate Meme Caption", disabled=button_disabled):
#                 with st.spinner("Generating caption..."):
#                     process_image("Meme Caption", st.session_state.laughbot_vision.generate_meme_caption)
                    
#         with col3:
#             if st.button("Roast This Image", disabled=button_disabled):
#                 with st.spinner("Preparing roast..."):
#                     process_image("Roast", st.session_state.laughbot_vision.roast_image)
        
#         # Display response in full width if we have one
#         if st.session_state.image_response["text"]:
#             st.divider()
#             st.header(f"🎭 {st.session_state.image_response['type']}")
#             st.markdown(st.session_state.image_response["text"], help="Click the copy icon to copy this text")