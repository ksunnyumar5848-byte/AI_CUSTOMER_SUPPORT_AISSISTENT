
from langchain_google_genai import ChatGoogleGenerativeAI
from config import get_Gemini_api_key,get_Gemini_api_model
def create_chat_model():
    """
         this methods are the simple create the chat model 
         from the langchain and create gemini goole chat model
         Creates the gemini chat model from the values in the .env file.
           Input: none. The API key and model name come from the configuration module.
           Output: a ChatOpenAI object that can generate customer-support replies
    """
    return ChatGoogleGenerativeAI(

        model=get_Gemini_api_model,
        api_key=get_Gemini_api_key,
        tempreature=0.3
        )