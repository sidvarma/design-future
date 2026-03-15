# Sara — Design Future Agent

Sara is a design futurist agent specializing in UX/UI and communication design trend forecasting. She helps designers develop a vision for the next year and build products that will positively impact the market.

## What Sara Does

- Predicts UX/UI and communication design trends for the next 12 months
- Researches live signals from across the design industry
- Connects trends to real human needs and market opportunities
- Holds a full multi-turn conversation — she remembers what you said earlier

---

## Requirements

- Python 3.10 or higher
- An Anthropic API key → get one at https://console.anthropic.com/

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/sidvarma/design-future.git
cd design-future
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Add your API key

```bash
cp .env.example .env
open .env
```

Replace `your_api_key_here` with your actual Anthropic API key:

```
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxxxx
```

Save and close the file.

---

## Run Sara

```bash
.venv/bin/python3 main.py
```

You'll see:

```
════════════════════════════════════════════════════════════
  SARA — Design Future Agent
  Your guide to the next year in UX/UI & communication design
════════════════════════════════════════════════════════════

Hello! I'm Sara...

You: What design trends will dominate in 2026?

Sara: ...
```

Type your questions and press Enter. Type `exit` to quit.

---

## Example Questions to Ask Sara

- *What typography trends will dominate in the next year?*
- *How is AI changing UI design in 2026?*
- *What color palettes will be trending for mobile apps?*
- *How do I future-proof my design portfolio?*
- *What communication design trends are emerging from social media?*

---

## Project Structure

```
design-future/
├── main.py           # Sara agent
├── requirements.txt  # Python dependencies
├── .env.example      # API key template
└── .gitignore
```

---

## Built With

- [Claude Agent SDK](https://docs.claude.com/en/api/agent-sdk/overview)
- [python-dotenv](https://pypi.org/project/python-dotenv/)
