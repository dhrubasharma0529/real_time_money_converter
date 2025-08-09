import requests 
from dotenv import load_dotenv
load_dotenv()
from groq import Groq

import os 
import json
import streamlit as st
groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def exchange_money(currency1,currency2,amount):
    try :
       
        url1 = f"https://api.exchangerate.host/list?access_key={os.getenv("EXCHANGE_KEY")}"
        url2 = f"https://api.exchangerate.host/live?access_key={os.getenv("EXCHANGE_KEY")}"
        url = "https://api.exchangerate.host/convert"
        
     
        params = {
            "access_key": os.getenv("EXCHANGE_KEY"),
            "from" : currency1,
            "to" :currency2,
            "amount":amount

                }
        response = requests.get(url=url,params=params)
        data = response.json()
        response1 = requests.get(url=url1)
        data1 = response1.json()
        response2 = requests.get(url=url2)
        data2= response2.json()
   
      
        
        if not data:
            print("I cant find the data")
       
        final_result = {
            "countries_short_currency_name" : data1.get("currencies","N/A"), # to give the details of country name and their related currency name
            "currrent_live_rate" : data2.get("quotes","N/A"), # to get the current live rate
            "converted_amount" : data.get("result","N/A") # to get the converted amount.
        }

        
        # data1 = response1.json()
    

       
        return json.dumps(final_result)
    except Exception as e:
         return json.dumps(f"error in fetching the exchagne rate{ str (e) }")


def get_exchange_properties ():
    print("this exchange function is called")
    return {
        "type":"function",
        "function":{
            "name" : "exchange_money",
            "description":"This Function is used to give the live exchange rate and give exchanged amount also.",
            "parameters" :{
                "type":"object",
                "properties":{
                    "currency1":{"type" : "string",
                                    "description" : "The short form of currency of  the country that you want to convert the currency of "},
                    "currency2" : {"type":"string",
                                    "description":"the short form of the currency of the country that you want to convert it to."},
                    "amount" :{"type":"number",
                               "description":"The amount of money you want to convert from one currency to another"}
                }, "required":['currency1','currency2','amount']
            }
        }
    }
def run_agent(user_query):
    system_prompt =  """You are a helpful assistant that must always use the tools provided when the user asks for real-time exchange rates.
      Do not guess values.
."""
    system_context = {
        "role":"system",
        "content":system_prompt
    }
    user_context = {
        "role":"user",
        "content":user_query
    }
    message = [system_context,user_context]
    tools = [get_exchange_properties()]
    available_function = {
        "exchange_money":exchange_money
    }
    
    llm_response = groq_client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages= message,
        tools = tools,
        tool_choice= "auto",
        max_completion_tokens= 2000

    )
   
    # print(llm_response.choices[0])
    llm_answer = llm_response.choices[0].message

    
    tool_call = llm_answer.tool_calls
  
    if tool_call:
       
        function_name = tool_call[0].function.name
        
              
        function_args = json.loads(tool_call[0].function.arguments)
       
              
        tool_response = available_function[function_name](**function_args)
        tool_context = {
            "role" :"tool",
            "tool_call_id" : tool_call[0].id,
            "name" : function_name,
            "content" : tool_response
        }
        message.append(tool_context)
        print(message)
        llm_response = groq_client.chat.completions.create(
            model = "llama-3.3-70b-versatile",
            messages = message,
            max_completion_tokens=2000,
           

        )
     
        return   llm_response.choices[0].message.content
    else :
        print("this answer is from without calling the tools")
     
        return llm_response.choices[0].message.content

# streamlit bata call huncha
# k ma pass function ani call vayesi llm ko system ra user context huna paryo paila
st.title("Money Exchange")
st.write("This helps to chagne the currency in real time.")
user_prompt = st.text_input("Enter Your query here.")
button = st.button("Submit")
if button:
    st.write("pass")
    z=run_agent(user_prompt)
    st.write(z)