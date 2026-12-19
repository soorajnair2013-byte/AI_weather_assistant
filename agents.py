from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


api_key = ""

llm = ChatGoogleGenerativeAI(
    api_key="",
    model = "gemini-3.5-flash",
    temperature = 0.3,
    max_tokens = 1024,
)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a concise software architecture assistant"),
    ("human", "Give 3 practical use for {technology} in FastAPI backends")
])


chain = prompt | llm | StrOutputParser()

response = chain.invoke({"technology": "Redis"})

print(response)