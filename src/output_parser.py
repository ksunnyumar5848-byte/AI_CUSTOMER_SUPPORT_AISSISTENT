
from typing import Literal
from pydantic import BaseModel ,Field ,ValidationError
from langchain_core.exceptions import OutputParserException
from langchain_core.output_parsers import PydanticOutputParser

class supportResponse(BaseModel):
    """
    here support the customber support 
    """
    response:str=Field(description="the reply the that what shoud be shown on the customer ")
    intent:Literal[
        "Billing",
        "Refund",               # fixed: was "Refound"
        "Technical Support",    # fixed: was "Technical_Support"
        "General Inquiry",      # fixed: was "Genral_Queary"
        "Other"
    ]=Field(description="The cetegory  of customer letest Message ")

    confidence:float=Field(     # fixed: was "confidance"
        ge=0,                   # fixed: was gt=0 (fallback uses 0)
        le=1,
        description="How sure the category is, as a number from 0 to 1 ")
    
    requires_human_support:bool=Field(   # fixed: was "require_Human_support"
        description="When a humman support agent should help the customer ")

def create_output_parser()->PydanticOutputParser:
    """ ye mere ko wahi chiz response karge jo mai supportResponse methods mai definde kiya hu 
    """
    return PydanticOutputParser(pydantic_object=supportResponse)



def parese_support_response(parser:PydanticOutputParser,model_text)->supportResponse:
    """
    Converts the model's text into a SupportResponse object.
        Input: parser, and model_text such as JSON with intent "Refund".
    Output: a SupportResponse, or a safe fallback when the text is invalid or incomplete.
    """
    text=model_text.strip()

    if text.startswith("```"):
        lines = text.splitlines()
        if lines and lines[-1].strip().startswith("```"):
                lines = lines[1:-1]
        else:
                lines = lines[1:]
        text = "\n".join(lines).strip() 

    try:
         return parser.parse(text)
    except(OutputParserException,ValidationError,ValueError):
         return supportResponse(
              response=(
                "I am sorry, I could not prepare the complete answer. "   # fixed: comma removed, so it is one string
                "Please try again or contact human support if you need help."
              ),
              intent="Other",
              confidence=0.0,                 # fixed: name
              requires_human_support=True     # fixed: name
         )
