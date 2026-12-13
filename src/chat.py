

from langchain_core.messages import AIMessage
from memory import get_message ,add_user_message, add_ai_message
from modal import create_chat_model
from prompts import create_chat_prompt
from output_parser import supportResponse,create_output_parser,parese_support_response


def message_to_text(ai_message)->str:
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
            if isinstance(block,str):
                text_parts.append(block)
            elif isinstance(block,dict):

                text_parts.append(str(block.get("text","")))

        return "".join(text_parts)
    return str(content)


def get_chat_response(session_id:str,user_message:str,model=None)->supportResponse:
    """
     Answers one customer message with the LangChain workflow.
         Input: session_id for this chat, and user_message, the text the customer typed.
         Output: a SupportResponse with the reply, intent, confidence, and human-support flag.
         Example: "I want my money back" can return the intent "Refund".
    """
    if model is None:
        model= create_chat_model()
    
    prompt=create_chat_prompt()

    parser=create_output_parser()

    history=get_message(session_id)

    chain=prompt | model

    try:
        ai_message=chain.invoke(
             {
                            "history": history,
                            "user_message": user_message,
                            "format_instructions": parser.get_format_instructions(),
             }
        )

    except Exception:
        parsed=supportResponse(
            resposne="I could not reach the AI service. "
                     "Check your internet connection and the OPENAI_API_KEY in your .env file, "
                    "then try again.",
                    intent="Other",
                    confidence=0.0,
                    requires_human_support=True,
        )
    else:
       parsed= parese_support_response(parser,message_to_text(ai_message))

    add_user_message(session_id,user_message)
    add_ai_message(session_id,parsed.response)

    return parsed



