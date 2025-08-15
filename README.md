# AI Agent for Windows Shell Commands

This project is an AI agent that uses Ollama's GPT model to execute Windows shell commands based on user prompts.

## Setup

1.  **Install Python:** Make sure you have Python 3.6 or later installed.
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Install Ollama:** Follow the instructions on the [Ollama website](https://ollama.ai/) to install and run Ollama.
4.  **Pull the model:**
    ```bash
    ollama pull llama2
    ```

## Usage

1.  **Run the script:**
    ```bash
    python main.py
    ```
2.  **Enter a prompt:** When prompted, enter a description of the task you want to perform. For example:
    *   "List all files in the current directory."
    *   "Create a new folder named `test`."
3.  **The agent will execute the command and display the output.**
4.  **To exit, type `exit`.**
