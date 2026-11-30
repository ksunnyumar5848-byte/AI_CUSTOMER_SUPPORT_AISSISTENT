
from typing import Literal
from pydantic import BaseModel ,Field ,ValidationError
from langchain_core.output_parsers import PydanticOutputParser

def supportResponse(BaseModel):
    """
    here support the customber support 
    """
    response:str=Field(description="the reply the that what shoud be shown on the customer ")
    intent:Literal[
        "Billing",
        "Refound",
        "Genral_Queary",
        "Technical_Support",
        "Other"
    ]=Field(description="The cetegory  of customer letest Message ")

    confidance:float=Field(
        gt=0,
        le=1,
        description="How sure the category is, as a number from 0 to 1 ")
    
    require_Humman_support:bool=Field(description="When a humman support agent should help the customer ")

def create_output_parser()->PydanticOutputParser:
    """ ye mere ko wahi chiz response karge jo mai supportResponse methods mai definde kiya hu 
    """
    return PydanticOutputParser(pydantic_object=supportResponse)



