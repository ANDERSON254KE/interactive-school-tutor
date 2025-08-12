# Yandex Interactive Tutor
(inspired by notebook lm )
feel free to add more details to the project ..Have fun ->
This project is an interactive tutor application that uses the Groq API to provide informative and engaging responses to user queries. The application loads documents from a specified folder and uses them to enhance the chat experience.

## Features

- Loads and processes documents from a specified folder.
- Uses the Groq API to generate responses to user queries.
- Cleans up responses to remove Markdown-like formatting.
- Provides an interactive chat interface with a system prompt for detailed and engaging answers.

## Prerequisites

- Python 3.x
- `pip` for package management
- Environment variables set up for the Groq API key

## Installation

1. **Clone the repository:**

   ```bash
   git clone https://github.com/ANDERSON254KE/interactive-schoool-tutor.git
   cd interactive-school-tutor
   ```

2. **Install the required packages:**

   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**

   Create a `.env` file in the root directory and add your Groq API key:

   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

## Usage

1. **Run the application:**

   ```bash
   python main.py
   ```

2. **Interact with the tutor:**

   - Type your questions or queries into the terminal.
   - Type `exit` or `quit` to end the session.

## Project Structure

- `main.py`: The main script that runs the interactive tutor application.
- `utils.py`: Contains utility functions for loading and processing documents.
- `chat.py`: Handles interactions with the Groq API.
- `requirements.txt`: Lists the Python packages required for the project.

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the My license 
## Contact

For questions or support, please contact [muhiaanderson4@gmail.com]
