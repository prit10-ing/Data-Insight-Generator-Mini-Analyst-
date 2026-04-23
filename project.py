import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

# Load env
load_dotenv()

st.set_page_config(page_title="AI Data Analyst", page_icon="📊", layout="wide")

st.markdown("""
<style>
body {
    background-color: #0f172a;
}
.main {
    background: linear-gradient(135deg, #0f172a, #1e293b);
    color: white;
}
h1, h2, h3 {
    color: white;
}
.stTextArea textarea {
    background-color: #1e293b;
    color: white;
    border-radius: 10px;
}
.stButton>button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6);
    color: white;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-weight: bold;
}
.card {
    background: #1e293b;
    padding: 20px;
    border-radius: 15px;
    margin-top: 20px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.3);
}
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center;'>📊 AI Data Insight Generator</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Analyze business problems like a data analyst 🚀</p>", unsafe_allow_html=True)

user_input = st.text_area(
    "Enter your data problem or insight:",
    placeholder="e.g. Sales dropped by 20% in last 3 months in west region",
    height=150
)

llm = HuggingFaceEndpoint(
    repo_id="openai/gpt-oss-120b:groq",
    task="text-generation",
    max_new_tokens=300,
    temperature=0.4
)

model = ChatHuggingFace(llm=llm)
parser = StrOutputParser()

# ---------------- PROMPTS ----------------
insight_prompt = PromptTemplate.from_template("""
You are a data analyst.

Analyze the data and give key insights in bullet points.

Data:
{input}
""")

reason_prompt = PromptTemplate.from_template("""
You are a data analyst.

Based on the data, give possible reasons for the situation.

Data:
{input}
""")

recommend_prompt = PromptTemplate.from_template("""
You are a data analyst.

Suggest actionable recommendations based on the data.

Data:
{input}
""")

chain = RunnableParallel(
    insights=insight_prompt | model | parser,
    reasons=reason_prompt | model | parser,
    recommendations=recommend_prompt | model | parser
)

if st.button("🚀 Analyze Data"):
    if user_input:
        with st.spinner("Analyzing..."):
            result = chain.invoke({"input": user_input})

            col1, col2, col3 = st.columns(3)

            with col1:
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.subheader("📊 Insights")
                st.write(result["insights"])
                st.markdown("</div>", unsafe_allow_html=True)

            
            with col2:
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.subheader("🔍 Reasons")
                st.write(result["reasons"])
                st.markdown("</div>", unsafe_allow_html=True)

            with col3:
                st.markdown("<div class='card'>", unsafe_allow_html=True)
                st.subheader("🚀 Recommendations")
                st.write(result["recommendations"])
                st.markdown("</div>", unsafe_allow_html=True)
    else:
        st.warning("⚠️ Please enter some data to analyze")


st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Built with ❤️ using LangChain & Streamlit</p>", unsafe_allow_html=True)