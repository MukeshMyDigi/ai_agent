import os
import re
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=OPENAI_API_KEY
)


def Extract_json(path):

    with open(path, "r", encoding="utf-8") as f:
        conversation_text = f.read()

    json_match = re.search(r"\{[\s\S]*\}", conversation_text)
    extracted_json = None

    if json_match:
        try:
            extracted_json = json.loads(json_match.group())
            print("Extracting...")
        except json.JSONDecodeError:
            print("invalid format")

    if extracted_json is None:
        prompt = ChatPromptTemplate.from_template(
            """
            Extract ONLY the valid JSON object from the conversation text below you can correct any misspelled word.
            Return STRICTLY valid JSON (no comments, no extra text).

            Conversation:
            {conversation}
            """
        )
        response = llm.invoke(prompt.format(conversation=conversation_text))

        try:
            extracted_json = json.loads(response.content)
        except json.JSONDecodeError:
            print("Error: not valid JSON.")
            exit()

    with open("patient_data.json", "w", encoding="utf-8") as f:
        json.dump(extracted_json, f, indent=4)



# Extract_json("/home/mukesh/MDR/AI Agent/conversation.txt")