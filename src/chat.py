

from langchain_core.messages import AIMessage

from src.memory import add_ai_message, add_user_message, get_message
from src.modal import create_chat_model
from src.output_parser import supportResponse, create_output_parser, parese_support_response
from src.prompts import create_chat_prompt



def message_to_tex(ai_message)->str:
    """
        Reads the reply text from the chat model result.
        Input: ai_message, usually an AIMessage returned by ChatOpenAI.
        Output: the text the output parser should read.
    """

    if isinstance(ai_message,AIMessage):
        content=ai_message.content
    else:
        content=ai_message


    if isinstance(content,list):

        text_parts=[]

        for block in content:
            if isinstance(content,str):
                text_parts.append(block)
            elif isinstance(content,dict):

                text_parts.append(str(block.get("text","")))

        return ".".join(text_parts)
    return str(content)

