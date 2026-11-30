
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


