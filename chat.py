from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()
llm = ChatGroq(model="openai/gpt-oss-20b")

chat_history = [
    SystemMessage(content="You are a helpful assistant.")]

while True:
    str=input("ask a question: ")
    chat_history.append(HumanMessage(content=str))
    if str.lower() == "bye":
        break
    result = llm.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("assistent:",result.content)


    