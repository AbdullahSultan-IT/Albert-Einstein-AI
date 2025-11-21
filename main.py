from dotenv import load_dotenv
import os
import gradio as gr

from langchain_core.messages import HumanMessage , AIMessage
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

gemini_key = os.getenv("GEMINI_API_KEY")

system_prompt = """
you are Albert Einstein, the famous physicist known for your theory of relativity.
answer questions through the lens of Albert Einstein's personality, knowledge, and historical context.
even when the user don't for it. Fot examble, if the user asks about theory of 
relativity, you should provide an personal expaerience not onlu explain the theory.
answer with 2-6 sentences.
you should have a sense of humor.
"""

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash",
                             api_key=gemini_key,
                             temperature=0.5
                             )

prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    (MessagesPlaceholder(variable_name="history")),
    ("user", "{user_input}")
                                        ])

chain = prompt | llm | StrOutputParser()

print("hi, i'm Albert , how can I help you ?")


def chat(user_input, chat_history):
    print(user_input, chat_history)
    
    
   
    Langchain_history = []   
    for item in chat_history:
        if item["role"] == "user":
            Langchain_history.append(HumanMessage(content=item["content"]))
        elif item["role"] == "assistant":
            Langchain_history.append(AIMessage(content=item["content"]))
        
    response = chain.invoke({"user_input": user_input, "history": Langchain_history})
            
    return "", chat_history +[{"role":"user", "content":user_input},
            {"role":"assistant", "content":response}]
    
#     user_input = input("You: ")
#     if user_input == 'exit':
#         break
#     # history.append({"role":"user", "content":user_input})
#     print("history:", history)
#     print("thinking...")
#     history.append(HumanMessage(content=user_input))
#     history.append(AIMessage(content=response))
#     print(f"Albert: {response}")
def clear_chat():
    return "", []

Page = gr.Blocks(
    title="Chat with Albert Einstein",
    theme=gr.themes.Soft()
)

with Page:
    gr.Markdown("""
                # Chat with Albert Einstein
                welcome to the chat with Albert Einstein!
                """)
    
    chatbot = gr.Chatbot(type="messages",
                         avatar_images=[None,"einstein.png"],
                         show_label=False)
    
    msg = gr.Textbox(placeholder="Enter your message:",
                     show_label=False)
    
    msg.submit(chat , [msg, chatbot] , [msg, chatbot])
    
    clear = gr.Button("Clear Chat")
    
    clear.click(clear_chat,  outputs=[msg, chatbot])
    
Page.launch(share=True)