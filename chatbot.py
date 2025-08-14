from state import State
from state import graph_builder
from langgraph.graph import START, END
from prompt import EXAMPLE_PROMPT
import os
from langchain.chat_models import init_chat_model
from langchain.prompts import ChatPromptTemplate



# 환경변수에서 OPENAI_API_KEY를 가져옴
import dotenv
dotenv.load_dotenv()

llm = init_chat_model("openai:gpt-4.1")



def chatbot(state: State):

    # 대화 이력을 한 문자열로 합쳐서 전달 (필요시 포맷 조정)
    if isinstance(state["messages"], list):
        user_input = "\n".join(str(m) for m in state["messages"])
    else:
        user_input = str(state["messages"])

    prompt = ChatPromptTemplate.from_messages([
        ("system", EXAMPLE_PROMPT),
        ("human", "{input}")
    ])
    llm_chain = prompt | llm
    return {"messages": [llm_chain.invoke({"input": user_input})]}


# The first argument is the unique node name
# The second argument is the function or object that will be called whenever
# the node is used.
graph_builder.add_node("chatbot", chatbot)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", END)

graph = graph_builder.compile()