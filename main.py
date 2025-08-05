import chainlit as cl
import os
from dotenv import load_dotenv
import groq

# Load environment variables
load_dotenv()

# Initialize Groq client if API key is available
groq_client = None
if os.getenv("GROQ_API_KEY"):
    groq_client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))

# Career advice data
CAREER_ADVICE = {
    "python": [
        "Software Developer",
        "Data Scientist", 
        "Backend Developer",
        "DevOps Engineer",
        "Machine Learning Engineer"
    ],
    "html": [
        "Frontend Developer",
        "Web Designer",
        "UI/UX Developer",
        "Full Stack Developer"
    ],
    "ml": [
        "Machine Learning Engineer",
        "Data Scientist",
        "AI Research Scientist",
        "MLOps Engineer"
    ],
    "javascript": [
        "Frontend Developer",
        "Full Stack Developer",
        "Node.js Developer",
        "React Developer"
    ],
    "java": [
        "Java Developer",
        "Android Developer",
        "Backend Developer",
        "Enterprise Software Developer"
    ],
    "sql": [
        "Database Administrator",
        "Data Analyst",
        "Business Intelligence Developer",
        "Data Engineer"
    ],
    "react": [
        "React Developer",
        "Frontend Developer",
        "Full Stack Developer",
        "UI Developer"
    ],
    "node": [
        "Node.js Developer",
        "Backend Developer",
        "Full Stack Developer",
        "API Developer"
    ]
}

@cl.on_chat_start
async def start():
    """Send a welcome message when the chat starts."""
    await cl.Message(
        content="Hi! Tell me your skills or interests and I'll suggest career paths."
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle incoming messages and provide career advice."""
    user_message = message.content.lower()
    
    # Check if message contains a question
    if "?" in user_message:
        if groq_client:
            # Use Groq LLM for questions
            try:
                response = groq_client.chat.completions.create(
                    messages=[
                        {
                            "role": "system",
                            "content": "You are a helpful career advisor. Provide thoughtful, practical advice for career-related questions."
                        },
                        {
                            "role": "user", 
                            "content": user_message
                        }
                    ],
                    model="llama3-8b-8192",
                    max_tokens=500
                )
                answer = response.choices[0].message.content
            except Exception as e:
                answer = f"I'd be happy to help with your career question! However, I'm having trouble processing that right now. Could you try rephrasing your question?"
        else:
            # Mock response when Groq is not available
            answer = "That's a great career question! I'd recommend researching that topic further and possibly consulting with a career counselor for personalized advice."
        
        await cl.Message(content=answer).send()
        return
    
    # Check for skills and provide career suggestions
    found_skills = []
    for skill, careers in CAREER_ADVICE.items():
        if skill in user_message:
            found_skills.append((skill, careers))
    
    if found_skills:
        response = "Based on your skills, here are some career paths you might consider:\n\n"
        for skill, careers in found_skills:
            response += f"**{skill.upper()} skills:**\n"
            for career in careers:
                response += f"• {career}\n"
            response += "\n"
        
        response += "Would you like to know more about any of these career paths?"
        await cl.Message(content=response).send()
    else:
        # Generic response for skills not in our database
        response = "Thanks for sharing your interests! While I don't have specific data for those skills yet, I'd recommend:\n\n"
        response += "• Researching careers that align with your interests\n"
        response += "• Looking into job boards like LinkedIn, Indeed, or Glassdoor\n"
        response += "• Connecting with professionals in your field of interest\n"
        response += "• Consider taking online courses to develop relevant skills\n\n"
        response += "What specific skills or technologies are you most interested in?"
        
        await cl.Message(content=response).send() 