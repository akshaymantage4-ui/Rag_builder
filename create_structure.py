#this template is used for every app building

#project folders
from pathlib import Path


folders=[
    "app",
    "app/templates",
    "app/static/css",
    "app/static/js",
    "worker",
    "infra",
    "scripts",
    "docs",
]

#Project files
files=[
    #root files
    "requirements.txt",
    ".gitignore",
    ".env",
    ".env.example",
    "README.md", 


    #backend files

    "app/__init__.py",
    "app/main.py",
    "app/config.py",
    "app/db.py",
    "app/aws.py",
    "app/vector.py"
    "app/rag.py",
    "app/memory.py",
    "app/guardrails.py", 
    "app/graph.py",
    "app/observability.py",

    #Fronted files

    "app/templates/index.html",
    "app/static/css/style.css",
    "app/static/js/app.js",

    #Document ingestion

    "worker/__init__.py",
    "worker/ingest.py",

    #Database
    "infra/schema.sql",
    "scripts/init_db.py",

    #Documentation
    "docs/SETUP.md",
    

]

def create_structure():
    for folder in folders:
        Path(folder).mkdir(parents=True,exist_ok=True)

    for file in files:
        path=Path(file)
        path.parent.mkdir(parents=True,exist_ok=True)
        path.touch(exist_ok=True)

    print("Project folders and files created successfully!")
    print(f"total folders:{len(folders)}")
    print(f"total files:{len(files)}")

if __name__=="__main__":
    create_structure()
