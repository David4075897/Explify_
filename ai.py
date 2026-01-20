from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.9
)

prompt_template = PromptTemplate(
    template="Explain the following topic in {style} style.\nTopic:\n{topic}",
    input_variables=["topic", "style"]
)

parser= StrOutputParser()
chain = prompt_template | model | parser