# AI Career Advisor - Chainlit Chatbot

An intelligent career advisor chatbot built with Chainlit that provides personalized career suggestions based on your skills and interests.

## Features

- 🤖 **Smart Career Suggestions**: Get career path recommendations based on your skills
- 💬 **Interactive Chat**: Natural conversation flow with welcome messages
- ❓ **Question Handling**: Answers career-related questions using Groq LLM
- 🔧 **Easy Setup**: Simple installation and configuration

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Groq API (Optional)

To enable advanced question answering with Groq LLM:

1. Get your API key from [Groq Console](https://console.groq.com/)
2. Edit the `.env` file and replace `your_groq_api_key_here` with your actual API key:

```env
GROQ_API_KEY=your_actual_groq_api_key_here
```

**Note**: The chatbot works without Groq API key, but will provide mock responses to questions.

### 3. Run the Application

```bash
chainlit run main.py
```

The application will start and open in your browser at `http://localhost:8000`.

## How to Use

### Starting a Conversation

1. Open the application in your browser
2. You'll see a welcome message: "Hi! Tell me your skills or interests and I'll suggest career paths."
3. Type your skills or interests

### Example Conversations

#### Skill-Based Career Suggestions

**User**: "I know Python and HTML"

**Bot**: 
```
Based on your skills, here are some career paths you might consider:

**PYTHON skills:**
• Software Developer
• Data Scientist
• Backend Developer
• DevOps Engineer
• Machine Learning Engineer

**HTML skills:**
• Frontend Developer
• Web Designer
• UI/UX Developer
• Full Stack Developer

Would you like to know more about any of these career paths?
```

#### Asking Questions

**User**: "What skills do I need to become a data scientist?"

**Bot**: (With Groq API) Provides detailed advice about required skills, education, and career path.

**Bot**: (Without Groq API) Provides general guidance about researching career paths.

## Supported Skills

The chatbot recognizes these skills and provides relevant career suggestions:

- **Python**: Software Developer, Data Scientist, Backend Developer, DevOps Engineer, Machine Learning Engineer
- **HTML**: Frontend Developer, Web Designer, UI/UX Developer, Full Stack Developer
- **ML**: Machine Learning Engineer, Data Scientist, AI Research Scientist, MLOps Engineer
- **JavaScript**: Frontend Developer, Full Stack Developer, Node.js Developer, React Developer
- **Java**: Java Developer, Android Developer, Backend Developer, Enterprise Software Developer
- **SQL**: Database Administrator, Data Analyst, Business Intelligence Developer, Data Engineer
- **React**: React Developer, Frontend Developer, Full Stack Developer, UI Developer
- **Node**: Node.js Developer, Backend Developer, Full Stack Developer, API Developer

## Project Structure

```
ai_career_advisor/
├── main.py              # Main Chainlit application
├── requirements.txt     # Python dependencies
├── .env                # Environment variables (API keys)
└── README.md          # This file
```

## Technology Stack

- **Chainlit**: Chat interface and application framework
- **Python-dotenv**: Environment variable management
- **Groq**: LLM integration for advanced question answering

## Customization

### Adding New Skills

To add support for new skills, edit the `CAREER_ADVICE` dictionary in `main.py`:

```python
CAREER_ADVICE = {
    "your_skill": [
        "Career Path 1",
        "Career Path 2",
        "Career Path 3"
    ]
}
```

### Modifying Responses

You can customize the welcome message and response logic by editing the functions in `main.py`.

## Troubleshooting

### Common Issues

1. **Port already in use**: Change the port with `chainlit run main.py --port 8001`
2. **Groq API errors**: Check your API key in the `.env` file
3. **Import errors**: Make sure all dependencies are installed with `pip install -r requirements.txt`

### Getting Help

- Check the [Chainlit documentation](https://docs.chainlit.io/)
- Review the [Groq API documentation](https://console.groq.com/docs)
- Ensure your Python environment is properly set up

## License

This project is open source and available under the MIT License. 