
from langchain_core.prompts import( 
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
    ChatPromptTemplate,
    MessagesPlaceholder
    )

SYSTEM_PROMPT="""
You are a polite and helpful customer support representative.

Answer the customer's latest question clearly and concisely.
Use earlier messages to understand what the customer has already told you.
Only state business rules that the customer has already provided.
When a policy, price, refund rule, or account detail is unknown, say that you
do not know and recommend contacting human support.

Choose exactly one intent for the latest customer message:
Billing, Refund, Technical Support, General Inquiry, or Other.

Set requires_human_support to true when the customer should talk to a person.
Set confidence to a number from 0 to 1.

{format_instructions}
""".strip()


def create_chat_prompt():

    # this is crete the system msg  behaiver ton and activite 
    system_Message_prompt=SystemMessagePromptTemplate.from_template(SYSTEM_PROMPT)


   # this is create a humna message through the user 
    Human_Message_prompt=HumanMessagePromptTemplate.from_template("{user_message}")

    return ChatPromptTemplate.from_messages(
        [
         system_Message_prompt,
         MessagesPlaceholder(variable_name="history") ,
         Human_Message_prompt,
          
        ]
    )
