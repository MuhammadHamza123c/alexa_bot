from dotenv import load_dotenv
import os
from groq import Groq
load_dotenv()
groq_api_key=os.getenv('groq_api_key')
client = Groq(api_key=groq_api_key)
memory=''
def ask_ai(text:str):
    global memory
    memory+='|User: '+text
    chat_completion = client.chat.completions.create(
    messages=[
   
        {
            "role": "system",
            "content": "Tum ak jarvis assistant ho tumna hamesha roman urdu ma jawab dana. Response 50 words sa zada na ho. Make sure response ma koi special characters na ho" 
        },
        # Set a user message for the assistant to respond to.
        {
            "role": "user",
            "content": f'Here is previous conversation history remember it: {memory} and here is current input: {text}',
        }
    ],

    # The language model which will generate the completion.
        model="openai/gpt-oss-safeguard-20b",
        
)

# Print the completion returned by the LLM.
    memory+='|Jarvis: '+ ' '+chat_completion.choices[0].message.content
    return(chat_completion.choices[0].message.content)