<p align="center">
  <a href="images/affiche.png">
    <img src="images/affiche.png" alt="Project logo" width="400">
  </a>
</p>

<h2 align="center">🤖 SCOR Hackathon — Automated Prompt Optimization Framework</h2>

<div align="center">

[![Hackathon](https://img.shields.io/badge/hackathon-SIA%20Partners-orange.svg)](https://www.sia-partners.com/fr)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

</div>

---

## 📘 Overview

This project was developed during the **SCOR x SIA Partners Hackathon**.  
It aims to **automate the generation and optimization of AI prompts** used internally at SCOR.  

Instead of manually writing complex prompts, our system leverages a framework of **automated AI agents** to:
- generate improved variations of user prompts,
- evaluate and store them in a database,
- and assist users in selecting the most effective ones.

---

## 🧠 Problem Statement

Creating high-quality prompts manually is time-consuming and inconsistent.  
SCOR employees needed a faster and smarter way to generate optimized prompts tailored to specific business use cases.

---

## 💡 Solution

Our framework introduces an **automated agent pipeline** that:
1. Takes a base prompt from the user.  
2. Generates multiple “mutated” versions using LLMs.  
3. Evaluates and ranks the new prompts.  
4. Stores them in a central MySQL database.  
5. Displays results in an interactive **Streamlit interface**.

![Architecture](Architecture_scheme.png)

---

## ⚙️ Tech Stack

- **Python 3.11+**
- **Streamlit** — User interface  
- **PyMySQL** — Database interaction  
- **OpenAI API / LLM (optional)** — For prompt mutation and evaluation  

---

## 🚀 Getting Started

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<username>/SIA-Scor-HGenAI-Hackathon.git
cd SIA-Scor-HGenAI-Hackathon
````

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Set up the database

Edit `database/db_utils.py` to include your MySQL credentials, then initialize:

```bash
python database/init_db.py
```

### 4️⃣ Run the Streamlit app

```bash
streamlit run handler/main.py
```

---

## 📁 Project Structure

```
├── database/
│   ├── init_db.py          # Create and initialize MySQL database
│   ├── insert_prompt.py    # Insert prompts
│   ├── fetch_prompts.py    # Fetch stored prompts
│   └── ...
├── handler/
│   ├── main.py             # Main Streamlit interface
│   ├── OG_handler.py       # Core logic for original prompts
│   ├── mutated-prompt-*.py # Generated prompt variants
│   └── ...
├── images/
│   └── affiche.png
├── Architecture_scheme.png
└── SCOR_Solution.pdf
```

---

## 🧑‍💻 Authors

@scartriche - Clément Morice - ECE Paris  
@ArthurDelf - Arthur Delfosse - ECE Paris  
@gfranque42 - Guillaume Franque - 42 Paris  
@replace_stan - Stanislas Barrage - 42 Paris  
@replace_lucas - Lucas Lorang - ECE Paris  
@kapi-23 - Kalvin Pichon - Université Grenoble  

---

## 🙏 Acknowledgments

Special thanks to **SCOR** and **SIA Partners** for organizing this hackathon and providing mentorship and resources.

