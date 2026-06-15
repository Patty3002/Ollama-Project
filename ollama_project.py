import ollama
from pathlib import Path
from docx import Document

folder = Path("C:\\Users\\Patrick\\Desktop\\Ollama Project\\.venv\\BUSADI Meetings\\2026")

all_text = ""
for file in folder.glob("*.docx"):
    doc = Document(file)
    text = "\n".join(p.text for p in doc.paragraphs if p.text.strip())
    all_text += f"\n\n--- Document: {file.name} --- \n{text}"

response = ollama.chat(
    model="llama3.1:8b",
    messages=[
        {"role": "system", "content": """
            You are a helpful assistant that summarizes documents. You should first read through all the files provided in the prompt,
            then create one summary for all the texts combined. The summary should be short, cover no more than one page and be organised into categories
        """},
        {"role": "user", "content": f""" You should first read through all the files provided in the prompt,
            then create one summary for all the texts combined. The summary should be short, cover no more than one page and be organised 
            into categories. \n\n{all_text}
        """}
    ]
)

print(response["message"]["content"])

# What I want to build:
# An agent that can be fine-tuned based on generated meeting minutes, documents, lists/spreadsheets and powerpoint slides
# to produce reports
# tailored specifically to BUSADI

