# # import os
# # import json
# # from dotenv import load_dotenv
# # from langchain_openai import ChatOpenAI
# # from langchain.memory import ConversationBufferMemory
# # from langchain.prompts import ChatPromptTemplate


# # load_dotenv()
# # OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# # llm = ChatOpenAI(
# #     model="gpt-4o-mini",
# #     temperature=0.7,
# #     api_key=OPENAI_API_KEY
# # )

# # memory = ConversationBufferMemory(memory_key="history", return_messages=True)

# # # Conversation file
# # conversation_file = "conversation.txt"

# # def save_to_file(role, message):
# #     """Append conversation to text file"""
# #     with open(conversation_file, "a", encoding="utf-8") as f:
# #         f.write(f"{role}: {message}\n")

# # # Form structure
# # FORM_STRUCTURE = {
# #     "personal_details": [
# #         "Full Name",
# #         "Date of Birth",
# #         "Gender",
# #         "Marital Status",
# #         "Phone Number",
# #         "Email",
# #         "Address"
# #     ],
# #     "policy_details": [
# #         "Insurance Plan",
# #         "Relationship to Insured"
# #     ],
# #     "medical_history": [
# #         "Current Medications",
# #         "Allergies",
# #         "Medical Conditions"
# #     ]
# # }

# # # Prompt template
# # prompt_template = ChatPromptTemplate.from_template("""
# # You are a friendly and conversational medical assistant chatbot.
# # Your task is to help the patient fill out their registration form step by step.

# # Form structure:
# # {form_structure}

# # Current form data (fields already filled):
# # {form_data}

# # Conversation so far:
# # {history}

# # Ask the user **one missing field at a time**, be natural and friendly.
# # Accept "No" or "Not applicable" for optional fields.
# # Once all fields are collected, return the **completed form in JSON**.

# # User: {input}
# # Chatbot:
# # """)

# # def chat_loop():
# #     print("Welcome to our medical family! Let's start your registration form.")
# #     print("You can type 'exit' anytime to quit.")

# #     # Reset conversation file
# #     open(conversation_file, "w", encoding="utf-8").close()

# #     # Initialize form data
# #     form_data = {
# #         "personal_details": {},
# #         "policy_details": {},
# #         "medical_history": {}
# #     }

# #     while True:
# #         user_input = input("You: ").strip()
# #         if user_input.lower() in {"exit", "quit", "bye"}:
# #             print("Chatbot: Thanks for sharing your details 🩺✨ Have a wonderful day!")
# #             save_to_file("User", user_input)
# #             save_to_file("Chatbot", "Thanks for sharing your details 🩺✨ Have a wonderful day!")
# #             break

# #         save_to_file("User", user_input)

# #         # Build prompt for LLM
# #         history_text = "\n".join([f"{m.type}: {m.content}" for m in memory.chat_memory.messages])
# #         prompt_text = prompt_template.format(
# #             form_structure=json.dumps(FORM_STRUCTURE, indent=2),
# #             form_data=json.dumps(form_data, indent=2),
# #             history=history_text,
# #             input=user_input
# #         )

# #         # Invoke LLM
# #         response_obj = llm.invoke(prompt_text)
# #         response = response_obj.content
# #         print("Chatbot:", response)
# #         save_to_file("Chatbot", response)

# #         # Update memory
# #         memory.chat_memory.add_user_message(user_input)
# #         memory.chat_memory.add_ai_message(response)

# #         # Try to extract JSON from response if model returns the completed form
# #         try:
# #             data = json.loads(response)
# #             # Update form_data with filled sections
# #             for section in ["personal_details", "policy_details", "medical_history"]:
# #                 if section in data:
# #                     form_data[section] = data[section]
# #         except:
# #             pass

# #     # Final form output
# #     print("\nFinal registration form:")
# #     print(json.dumps(form_data, indent=2))

# # if __name__ == "__main__":
# #     chat_loop()





# import speech_recognition as sr
# import pyttsx3
# import os
# import json
# from dotenv import load_dotenv
# from langchain_openai import ChatOpenAI
# from langchain.memory import ConversationBufferMemory
# from langchain.prompts import ChatPromptTemplate

# # ----------------------------
# # AUDIO FUNCTIONS
# # ----------------------------
# r = sr.Recognizer()

# def text_to_audio(text):
#     """Convert text to speech"""
#     engine = pyttsx3.init()
#     engine.say(text)
#     engine.runAndWait()

# # def record_text():
# #     """Listen from microphone and convert to text"""
# #     print("Speak now...")
# #     with sr.Microphone() as source:
# #         r.adjust_for_ambient_noise(source, duration=0.1)
# #         try:
# #             audio = r.listen(source, timeout=0.8)
# #             text = r.recognize_google(audio)
# #             print(f"You (voice): {text}")
# #             return text
# #         except sr.WaitTimeoutError:
# #             print("No speech detected within timeout.")
# #             return None
# #         except sr.RequestError as e:
# #             print(f"Could not connect to Google STT service: {e}")
# #             return None
# #         except sr.UnknownValueError:
# #             print("Sorry, I couldn’t understand the audio.")
# #             return None


# def record_text():
#     """Listen from microphone and convert to text"""
#     print("Speak now...")
#     with sr.Microphone() as source:
#         r.adjust_for_ambient_noise(source, duration=0.5)

#         # Auto-stop when silence is detected
#         r.pause_threshold = 2.0   # seconds of silence before stopping listening
#         r.non_speaking_duration = 0.3  # ignore very short noises

#         try:
#             audio = r.listen(source, timeout=5)  
#             # timeout=5 → max wait time for user to START speaking

#             text = r.recognize_google(audio)
#             print(f"You (voice): {text}")
#             return text
#         except sr.WaitTimeoutError:
#             print("No speech detected within timeout.")
#             return None
#         except sr.RequestError as e:
#             print(f"Could not connect to Google STT service: {e}")
#             return None
#         except sr.UnknownValueError:
#             print("Sorry, I couldn’t understand the audio.")
#             return None


# # ----------------------------
# # LLM + MEMORY SETUP
# # ----------------------------
# load_dotenv()
# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# llm = ChatOpenAI(
#     model="gpt-4o-mini",
#     temperature=0.7,
#     api_key=OPENAI_API_KEY
# )

# memory = ConversationBufferMemory(memory_key="history", return_messages=True)

# conversation_file = "conversation.txt"

# def save_to_file(role, message):
#     with open(conversation_file, "a", encoding="utf-8") as f:
#         f.write(f"{role}: {message}\n")

# # ----------------------------
# # FORM STRUCTURE
# # ----------------------------
# FORM_STRUCTURE = {
#     "personal_details": [
#         "Full Name",
#         "Date of Birth",
#         "Gender",
#         "Marital Status",
#         "Phone Number",
#         "Email",
#         "Address"
#     ],
#     "policy_details": [
#         "Insurance Plan",
#         "Relationship to Insured"
#     ],
#     "medical_history": [
#         "Current Medications",
#         "Allergies",
#         "Medical Conditions"
#     ]
# }

# prompt_template = ChatPromptTemplate.from_template("""
# You are a conversational medical assistant chatbot.
# Your task is to help the patient fill out their registration form step by step.

# Form structure:
# {form_structure}

# Current form data (fields already filled):
# {form_data}

# Conversation so far:
# {history}

# Ask the user one missing field at a time, be natural and friendly do not use emojis or any slang.
# Accept "No" or "Not applicable" for optional fields.
# Once all fields are collected, return the completed form in JSON.

# User: {input}
# Chatbot:
# """)

# # ----------------------------
# # MAIN CHAT LOOP
# # ----------------------------
# def chat_loop():
#     print("Welcome to our medical family. Let's start your registration form.")
#     # print("You can say 'exit' anytime to quit.")
#     print("Choose input mode: [1] Text  [2] Voice")

#     mode = input("Enter choice (1/2): ").strip()

#     open(conversation_file, "w", encoding="utf-8").close()

#     form_data = {
#         "personal_details": {},
#         "policy_details": {},
#         "medical_history": {}
#     }

#     while True:
#         if mode == "2":
#             user_input = record_text()
#             if not user_input:
#                 continue
#         else:
#             user_input = input("You: ").strip()

#         if user_input.lower() in {"exit", "quit", "bye"}:
#             farewell = "Thanks for sharing your details. Have a wonderful day!"
#             print("Chatbot:", farewell)
#             text_to_audio(farewell)
#             save_to_file("User", user_input)
#             save_to_file("Chatbot", farewell)
#             break

#         save_to_file("User", user_input)

#         history_text = "\n".join([f"{m.type}: {m.content}" for m in memory.chat_memory.messages])
#         prompt_text = prompt_template.format(
#             form_structure=json.dumps(FORM_STRUCTURE, indent=2),
#             form_data=json.dumps(form_data, indent=2),
#             history=history_text,
#             input=user_input
#         )

#         response_obj = llm.invoke(prompt_text)
#         response = response_obj.content

#         print("Chatbot:", response)
#         text_to_audio(response)
#         save_to_file("Chatbot", response)

#         memory.chat_memory.add_user_message(user_input)
#         memory.chat_memory.add_ai_message(response)

#         # Try JSON extraction
#         try:
#             data = json.loads(response)
#             for section in ["personal_details", "policy_details", "medical_history"]:
#                 if section in data:
#                     form_data[section] = data[section]
#         except:
#             pass

#     print("\nFinal registration form:")
#     print(json.dumps(form_data, indent=2))

# # ----------------------------
# if __name__ == "__main__":
#     chat_loop()



import os
import json
import tempfile
import numpy as np
import sounddevice as sd
import scipy.io.wavfile as wav
import whisper
import pyttsx3
import warnings
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.memory import ConversationBufferMemory
from langchain.prompts import ChatPromptTemplate

# ----------------------------
# AUDIO FUNCTIONS
# ----------------------------
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")

# Load Whisper model
whisper_model = whisper.load_model("base")

def text_to_audio(text):
    """Convert text to speech"""
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

def record_text(duration=5, fs=16000):
    """Record from microphone and convert to text using Whisper"""
    print("🎤 Speak now...")
    recording = sd.rec(int(duration * fs), samplerate=fs, channels=1, dtype=np.int16)
    sd.wait()

    # Save temporary WAV file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmpfile:
        wav.write(tmpfile.name, fs, recording)
        audio_path = tmpfile.name

    # Transcribe with Whisper
    result = whisper_model.transcribe(audio_path)
    os.remove(audio_path)  # cleanup
    text = result["text"].strip()
    print(f"You (voice): {text}")
    return text if text else None

# ----------------------------
# LLM + MEMORY SETUP
# ----------------------------
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
    api_key=OPENAI_API_KEY
)

memory = ConversationBufferMemory(memory_key="history", return_messages=True)

conversation_file = "conversation.txt"

def save_to_file(role, message):
    with open(conversation_file, "a", encoding="utf-8") as f:
        f.write(f"{role}: {message}\n")

# ----------------------------
# FORM STRUCTURE
# ----------------------------
FORM_STRUCTURE = {
    "personal_details": [
        "Full Name",
        "Date of Birth",
        "Gender",
        "Marital Status",
        "Phone Number",
        "Email",
        "Address"
    ],
    "policy_details": [
        "Insurance Plan",
        "Relationship to Insured"
    ],
    "medical_history": [
        "Current Medications",
        "Allergies",
        "Medical Conditions"
    ]
}

prompt_template = ChatPromptTemplate.from_template("""
You are a conversational medical assistant chatbot.
Your task is to help the patient fill out their registration form step by step.

Form structure:
{form_structure}

Current form data (fields already filled):
{form_data}

Conversation so far:
{history}

Ask the user one missing field at a time, be natural and friendly do not use emojis or any slang.
Accept "No" or "Not applicable" for optional fields.
Once all fields are collected, return the completed form in JSON.

User: {input}
Chatbot:
""")

# ----------------------------
# MAIN CHAT LOOP
# ----------------------------
def chat_loop():
    print("Welcome to our medical family. Let's start your registration form.")
    print("Choose input mode: [1] Text  [2] Voice")

    mode = input("Enter choice (1/2): ").strip()

    open(conversation_file, "w", encoding="utf-8").close()

    form_data = {
        "personal_details": {},
        "policy_details": {},
        "medical_history": {}
    }

    while True:
        if mode == "2":
            user_input = record_text()
            if not user_input:
                continue
        else:
            user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit", "bye"}:
            farewell = "Thanks for sharing your details. Have a wonderful day!"
            print("Chatbot:", farewell)
            text_to_audio(farewell)
            save_to_file("User", user_input)
            save_to_file("Chatbot", farewell)
            break

        save_to_file("User", user_input)

        history_text = "\n".join([f"{m.type}: {m.content}" for m in memory.chat_memory.messages])
        prompt_text = prompt_template.format(
            form_structure=json.dumps(FORM_STRUCTURE, indent=2),
            form_data=json.dumps(form_data, indent=2),
            history=history_text,
            input=user_input
        )

        response_obj = llm.invoke(prompt_text)
        response = response_obj.content

        print("Chatbot:", response)
        text_to_audio(response)
        save_to_file("Chatbot", response)

        memory.chat_memory.add_user_message(user_input)
        memory.chat_memory.add_ai_message(response)

        # Try JSON extraction
        try:
            data = json.loads(response)
            for section in ["personal_details", "policy_details", "medical_history"]:
                if section in data:
                    form_data[section] = data[section]
        except:
            pass

    print("\nFinal registration form:")
    print(json.dumps(form_data, indent=2))

# ----------------------------
if __name__ == "__main__":
    chat_loop()
