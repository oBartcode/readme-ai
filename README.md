# 📄 readme-ai

A CLI tool that automatically generates professional README files for your projects using Anthropic's Claude AI.

## ✨ Features

- 🔍 Scans your project structure and source files
- 🤖 Uses Claude AI to generate a professional README
- 📁 Supports multiple programming languages
- ⚡ Fast and easy to use

## 🚀 Installation

```bash
git clone https://github.com/oBartcode/readme-ai.git
cd readme-ai
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## ⚙️ Configuration

Create a `.env` file in the root folder:


## 📖 Usage

```bash
# Generate README for current folder
python main.py .

# Generate README for another project
python main.py C:\path\to\your\project
```

## 🛠️ Tech Stack

- [Python](https://python.org)
- [Anthropic Claude API](https://anthropic.com)
- [Typer](https://typer.tiangolo.com)
- [Rich](https://rich.readthedocs.io)

## 📝 License

MIT License