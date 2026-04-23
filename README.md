# 📊 AI Data Insight Generator (Mini Analyst)

An AI-powered application that analyzes business problems and generates insights, possible reasons, and actionable recommendations using LangChain and open-source LLMs.

---

## 🚀 Features

- 📊 Generate key business insights  
- 🔍 Identify possible reasons behind trends  
- 🚀 Get actionable recommendations  
- ⚡ Fast processing using RunnableParallel  
- 🎨 Clean and modern Streamlit UI  

---

## 🧩 Tech Stack

- **LangChain** (PromptTemplate, RunnableParallel, LCEL)
- **HuggingFace Endpoint** (Open-source LLM)
- **Streamlit** (Frontend UI)
- **Python**
- **dotenv** (Environment variables)

---

## 💡 Example

### Input:



### Output:

**📊 Insights:**
- Sales decline observed in west region  
- Continuous drop over 3 months  

**🔍 Reasons:**
- Increased competition  
- Seasonal demand changes  

**🚀 Recommendations:**
- Run targeted marketing campaigns  
- Analyze competitor pricing  
- Improve product offerings  

---

## ⚙️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/your-username/data-insight-generator.git
cd data-insight-generator


HUGGINGFACEHUB_API_TOKEN=your_api_key_here

streamlit run app.py


🧠 How it Works
User enters business problem or data insight
Input is passed to multiple prompts
RunnableParallel processes:
Insights
Reasons
Recommendations
Results are displayed in structured UI

🎯 Learning Outcomes
Understanding LangChain runnables
Using RunnableParallel for multi-output tasks
Prompt engineering
Building real-world AI applications
🔮 Future Improvements
📁 CSV upload support
📈 Data visualization (charts)
🤖 Chat-based interface
🌍 Multi-language support