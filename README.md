# GenAI Gateway Scaffold

This project is a clean, organized starter template for building AI Chatbots. It shows how to connect to **Google Gemini** and **OpenAI** APIs, create a web chat interface using **Gradio**, and share it publicly on the internet using **Ngrok**.

## Project Structure

- `apps/` — Your main chatbot web applications.
  - `Chat_local_Ui.py`: Runs the chatbot locally on the system.
  - `Chat_public_Ui.py`: Runs the chatbot and gives a public link accessible over public internet
- `recipes/` — Simple practice scripts to test different AI features.
  - `Gemini_chat_history.py`: Tests chatbot conversation memory.
  - `Gemini_config_tuning.py`: Tests changing model behaviors.
  - `Gemini_vision.py`: Tests sending images to Gemini.
  - `OpenaiModel_config_tuning.py`: Tests the OpenAI API setup.

##  Changing Chatbot Personas
Inside the code, you can easily change how the AI behaves by updating its `system_instruction`. This project includes configurations for three different fun behaviors:
1. **Batman** (Replies using the gritty tone of the DC comic character)
2. **Chef** (Replies with cooking ideas and advice)

##  How to Run the Project

### 1. Set up your secret sauce/keys
 Copy the file `env.example` , rename it to ".env", and fill in your keys/secret sauce



### 2. Install Dependencies
Run this command in the terminal to install all the required Python libraries:
```bash
pip install -r requirements.txt
```

### 3. Start the Public Chatbot
Run the public app script:
```bash
python apps/Chat_public_Ui.py
```
A secure public link will be visible in terminal , it NATS the I/O between the local server and public url

