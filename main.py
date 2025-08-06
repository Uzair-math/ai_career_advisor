import chainlit as cl
import os
from dotenv import load_dotenv
import groq
load_dotenv()

# Initialize Groq client if API key is available
groq_client = None
if os.getenv("GROQ_API_KEY"):
    groq_client = groq.Groq(api_key=os.getenv("GROQ_API_KEY"))


@cl.on_chat_start
async def start():
    """Runs when chat starts - similar to Streamlit's main flow"""
    await cl.Message(
        content="Hi! Tell me your skills or interests and I'll suggest career paths."
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """Handle incoming messages and provide career advice using Groq API."""
    import asyncio
    user_msg = message.content.lower()
    conversation_history = []
    conversation_history.append(f"User: {message.content}")

    # Simulate thinking (great UX feature)
    async with cl.Step(name="thinking") as step:
        await asyncio.sleep(1)
        step.output = "Processing your message..."

    if groq_client:
        try:
            response = groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful career advisor called AI-Career-Advisor. Provide thoughtful, practical advice for career-related questions."
                    },
                    {
                        "role": "user",
                        "content": message.content
                    }
                ],
                model="llama3-8b-8192",
                max_tokens=500
            )
            answer = response.choices[0].message.content
        except Exception as e:
            answer = f"I'm having trouble processing your request right now. Could you try again later?"
    else:
        answer = "I'm unable to access the AI advisor at the moment. Please check your Groq API key or try again later."

    await cl.Message(content=answer).send() 
