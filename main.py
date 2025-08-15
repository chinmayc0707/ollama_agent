import os
import ollama

def main():
    while True:
        prompt = input("Enter a prompt: ")
        if prompt.lower() == "exit":
            break

        response = ollama.chat(
            model="llama2",
            messages=[
                {
                    "role": "user",
                    "content": f"You are an AI assistant that can execute Windows shell commands. Please provide a Windows shell command to: {prompt}",
                },
            ],
        )

        command = response["message"]["content"]
        print(f"Executing command: {command}")

        # Execute the command
        stream = os.popen(command)
        output = stream.read()
        print(output)

if __name__ == "__main__":
    main()
