
from langchain_core.chat_history import InMemoryChatMessageHistory

from langchain_core.messages import AIMessage,BaseMessage, HumanMessage

_session_history:dict["str",InMemoryChatMessageHistory]={

}

def get_session_history(session_id:str)->InMemoryChatMessageHistory:
    """
       in this methods create a user message history 
       if user id are not found then create a new message 
    """

    if not session_id in _session_history:
        _session_history[session_id]=InMemoryChatMessageHistory()
    return _session_history[session_id]


def get_message(session_id:str)->list[BaseMessage]:
    """
     in this methods find the user history message 
    """
    return list(get_session_history(session_id).messages)



def add_user_message(session_id: str, message: str) -> None:
    """
    Saves the customer's message in that session's history.
    Input: session_id, and message, the text the customer typed.
    Output: none. The history gains one HumanMessage.
    Example: add_user_message("session-1", "I need a refund") stores that sentence.
    """
    human_message = HumanMessage(content=message)
    get_session_history(session_id).add_message(human_message)


def add_ai_message(session_id: str, message: str) -> None:
    """
    Saves the chatbot reply in that session's history.
    Input: session_id, and message, the reply text shown to the customer.
    Output: none. The history gains one AIMessage.
    """
    ai_message = AIMessage(content=message)
    get_session_history(session_id).add_message(ai_message)


def clear_history(session_id: str) -> None:
    """
    Deletes every saved message for one Streamlit session.
    Input: session_id for the chat that should start over.
    Output: none. The next get_messages call returns an empty list.
    """
    if session_id in _session_history:
        _session_history[session_id].clear()


