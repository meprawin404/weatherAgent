# weatherAgent

weatherAgent is a simple Python project for building and testing weather data agents using OpenAI's API and real-time weather data.

## Features

- **Weather Query Tool:**
  - Fetches current weather for any city using the wttr.in API.
  - Handles errors and provides user-friendly messages.
- **Command Execution Tool:**
  - Allows running shell commands from Python (for advanced automation).
- **Chatbot Interface:**
  - Uses OpenAI's GPT models to interact with users and answer queries.

## File Structure

- `Agent.py`: Implements weather fetching and command execution tools.
- `tryMain.py`: Simple chatbot interface using OpenAI's API.
- `requirements.txt`: Lists required Python packages.

## How to Use

1. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

2. **Set up your OpenAI API key**
   - Create a `.env` file in this folder with your OpenAI API key:
     ```env
     OPENAI_API_KEY=your-key-here
     ```

3. **Run the weather agent**
   ```sh
   python Agent.py
   ```
   - You can import and use `get_weather(city)` in your own scripts.

4. **Run the chatbot**
   ```sh
   python tryMain.py
   ```
   - Type your question and get a response from the GPT model.

## Example Usage

```python
from Agent import get_weather
print(get_weather("London"))
```

## Purpose

This project is for learning, experimenting, and automating weather data queries and simple agent logic using Python and OpenAI.
