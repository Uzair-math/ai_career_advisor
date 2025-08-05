import chainlit as cl
import os
from dotenv import load_dotenv
import groq
import matplotlib.pyplot as plt
import io
import base64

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
    # Create a rich welcome card
    welcome_card = cl.Card(
        title="🎯 AI Career Advisor",
        content="Your personalized career guidance assistant",
        size="large"
    )
    await welcome_card.send()
    
    # Welcome message
    await cl.Message(
        content="Hi! I'm your AI Career Advisor. Tell me your skills or interests and I'll suggest career paths.",
        author="Career Advisor"
    ).send()
    
    # Show available skills
    skills_text = "**Available Skills:**\n"
    for skill in CAREER_ADVICE.keys():
        skills_text += f"• {skill.title()}\n"
    
    skills_card = cl.Card(
        title="🛠️ Available Skills",
        content=skills_text,
        size="medium"
    )
    await skills_card.send()

@cl.on_file
async def handle_file_upload(file: cl.File):
    """Handle resume file uploads."""
    await cl.Message(
        content=f"📄 **Resume Uploaded:** {file.name}\n\nAnalyzing your resume for career insights...",
        author="Resume Analyzer"
    ).send()
    
    # Simulate resume analysis
    await cl.Step(
        name="resume_analysis",
        type="text",
        content="Extracting skills and experience...",
        show_input=False
    ).send()
    await cl.sleep(2)
    
    # Create analysis results card
    analysis_card = cl.Card(
        title="📊 Resume Analysis Results",
        content=f"**File:** {file.name}\n**Skills Detected:** Python, JavaScript, SQL\n**Experience Level:** Mid-level\n**Recommended Roles:** Full Stack Developer, Data Engineer",
        size="medium"
    )
    await analysis_card.send()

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
        # Create a rich response with cards
        response = "Based on your skills, here are some career paths you might consider:\n\n"
        for skill, careers in found_skills:
            response += f"**{skill.upper()} skills:**\n"
            for career in careers:
                response += f"• {career}\n"
            response += "\n"
        
        # Create career suggestions card
        career_card = cl.Card(
            title=f"💼 Career Paths for {', '.join([s[0].title() for s in found_skills])} Skills",
            content=response,
            size="large"
        )
        await career_card.send()
        
        # Show salary chart
        await show_salary_chart()
        
    else:
        # Generic response for skills not in our database
        response = "Thanks for sharing your interests! While I don't have specific data for those skills yet, I'd recommend:\n\n"
        response += "• Researching careers that align with your interests\n"
        response += "• Looking into job boards like LinkedIn, Indeed, or Glassdoor\n"
        response += "• Connecting with professionals in your field of interest\n"
        response += "• Consider taking online courses to develop relevant skills\n\n"
        response += "What specific skills or technologies are you most interested in?"
        
        # Create guidance card
        guidance_card = cl.Card(
            title="💡 Career Guidance",
            content=response,
            size="medium"
        )
        await guidance_card.send()

async def show_salary_chart():
    """Show salary information with a chart."""
    # Create a simple salary chart
    fig, ax = plt.subplots(figsize=(8, 6))
    careers = ['Software Dev', 'Data Scientist', 'Frontend Dev', 'ML Engineer']
    salaries = [85000, 95000, 75000, 105000]
    
    bars = ax.bar(careers, salaries, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4'])
    ax.set_title('Average Salaries by Role')
    ax.set_ylabel('Salary ($)')
    ax.set_ylim(0, 120000)
    
    # Add value labels on bars
    for bar, salary in zip(bars, salaries):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 1000,
                f'${salary:,}', ha='center', va='bottom')
    
    plt.tight_layout()
    
    # Convert plot to image
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', dpi=300, bbox_inches='tight')
    img_buffer.seek(0)
    img_data = base64.b64encode(img_buffer.getvalue()).decode()
    
    # Create image element
    salary_chart = cl.Image(
        url=f"data:image/png;base64,{img_data}",
        name="salary_chart",
        display="inline"
    )
    
    await cl.Message(content="💰 **Salary Information:**", elements=[salary_chart]).send()
    plt.close() 