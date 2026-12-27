# LangChain Practice

## Environment variables
Create a file named `.env` in `Prompts/` (and in `Models/`), paste this and fill in your keys.

```env
GROQ_API_KEY=
OPENAI_API_KEY=
OPENAI_API_KEY_V2=
GROQ_OPENAI_URL=https://api.groq.com/openai/v1
GOOGLE_API_KEY=
HUGGINGFACEHUB_API_TOKEN=
```

## Setup on a new PC (PowerShell)
```powershell
git clone <your-repo-url> Langchain
cd Langchain\Prompts
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip install -e .
```
