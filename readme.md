# AI Research Agent 🤖

An AI-powered research assistant built using **Python, LangChain, and Google Gemini**. This application takes a user's research query, searches the internet and Wikipedia, and generates a structured research response with relevant sources and tools used.

## 🚀 Features

- **AI-Powered Research:** Uses Google Gemini to understand user queries and generate research responses.
- **Web Search:** Uses DuckDuckGo to retrieve information from the internet.
- **Wikipedia Integration:** Fetches additional information using Wikipedia.
- **Tool Calling Agent:** Uses LangChain to allow the AI agent to select and execute the appropriate tools.
- **Structured Output:** Uses Pydantic to validate and structure the research response.
- **Save Research:** Saves research information into a text file (`research_output.txt`).

## 🛠️ Technologies Used

- Python
- LangChain
- Google Gemini
- DuckDuckGo Search
- Wikipedia API
- Pydantic
- Python-dotenv

## 📁 Project Structure

```text
AI-Research-Agent/
│
├── main.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/AI-Research-Agent.git
```

### 2. Navigate to the Project Folder

```bash
cd AI-Research-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory.

Add your Google Gemini API key:

```env
GOOGLE_API_KEY=your_google_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Note:** Never share or upload your actual API key to GitHub.

### 7. Run the Application

```bash
python main.py
```

Enter your research topic when prompted:

```text
What can I help you research?
```

The AI agent will search for information, generate a structured research response, and display the result in JSON format.

## 📄 Sample Output

```json
{
    "topic": "Artificial Intelligence",
    "summary": "Artificial Intelligence is...",
    "sources": [
        "DuckDuckGo Search",
        "Wikipedia"
    ],
    "tools_used": [
        "search_tool",
        "wiki_tool"
    ]
}
```

*The actual response depends on the research query and tools selected by the agent.*

## 💾 Research Output

The application includes a save tool that stores research information in:

```text
research_output.txt
```

The file is created automatically when the save tool is used.

## 🔮 Future Improvements

- Add a web-based user interface.
- Support PDF research report generation.
- Add conversation history.
- Improve source references and citations.
- Deploy the application to a cloud platform.

## 👨‍💻 Pranay Machireddy

Developed as a Python and Generative AI project to explore AI agents, tool calling, and automated research using LangChain and Google Gemini.
