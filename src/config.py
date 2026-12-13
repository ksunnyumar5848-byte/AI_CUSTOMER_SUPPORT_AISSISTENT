
import sys
import os
from dotenv import load_dotenv
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent


load_dotenv(PROJECT_ROOT /".env")


class ConfigurationError(Exception):
    """
    Raised when a required setting in the .env file is missing.
    The Streamlit page catches it and shows the setup steps.
    """

def get_Gemini_api_key():
    """
       this methods are the cheak the api key 
       suppose you have not any api key in the dot env file 
       then it provide a error and cheak the api key 

    """

    api_key=os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        sys.exit("in the dot env file not the api key")
    
    return api_key

def get_Gemini_api_model():
    """
    this methods are simple cheak the Gemini api modal 

    suppose you have not the api modal in the .env file 
    then rease a error 
    """
    model_name=os.getenv("GEMINI_API_MODAL","gemini-3.6-flash")

    print(model_name)

    if not model_name:
        sys.exit("you have the not gemini Api modal in the .env file ")
    return model_name

