# Placeholder README
# Lab: Code Testing with GitHub Copilot (Python)

## Objective

In this lab you will:

1. Explore an existing Python codebase.
2. Use GitHub Copilot to help you write unit tests with `pytest`.
3. Refactor code safely using tests as a safety net.
4. Experience Copilot both as a code completion tool and as a "pair programmer" through chat.

---

## Setup

1. **Clone or create this repo**
   ```bash
   git clone <your-repo-url> copilot-testing-lab
   cd copilot-testing-lab

# create and activate virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

# install dependencies
pip install -r requirements.txt

# verify the test works
pytest
