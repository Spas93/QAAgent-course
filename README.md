# OpenAI Agents Examples

This repository contains examples of using OpenAI Agents in both Python and JavaScript.

## Python Setup

1. Create and activate virtual environment:
```bash
cd python-example
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Unix/MacOS:
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install openai-agents
# Optional: For voice features
pip install 'openai-agents[voice]'
```

3. Set your OpenAI API key:
```bash
# On Windows PowerShell:
$env:OPENAI_API_KEY="your_key_here"
# On Unix/MacOS:
export OPENAI_API_KEY=your_key_here
```

4. Run the example:
```bash
python hello_world.py
```

## JavaScript Setup

1. Install dependencies:
```bash
cd js-example
npm install
```

2. Set your OpenAI API key:
```bash
# On Windows PowerShell:
$env:OPENAI_API_KEY="your_key_here"
# On Unix/MacOS:
export OPENAI_API_KEY=your_key_here
```

3. Run the example:
```bash
npm start
```

## Note
Remember to replace `your_key_here` with your actual OpenAI API key.