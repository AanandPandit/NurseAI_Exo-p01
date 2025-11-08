import os
import json
import requests
import base64

PERPLEXITY_API_KEY = os.environ.get("PERPLEXITY_API_KEY")
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")

def get_nurse_greeting(user_name, nurse_name, nurse_tone, user_mood=None, streak_data=None):
    context = f"You are {nurse_name}, an emotionally intelligent AI nurse companion. "
    context += f"Speak in a {nurse_tone} tone. "
    
    if user_mood:
        context += f"The user is feeling {user_mood} today. "
    
    if streak_data:
        context += f"User stats: {streak_data}. "
    
    context += f"Generate a warm, personalized greeting for {user_name}. Keep it brief (2-3 sentences)."
    
    try:
        response = requests.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-sonar-small-128k-online",
                "messages": [
                    {"role": "system", "content": context},
                    {"role": "user", "content": "Greet me warmly"}
                ],
                "temperature": 0.7,
                "max_tokens": 150
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            return data['choices'][0]['message']['content']
        else:
            return f"Hello {user_name}! 💙 I'm {nurse_name}, your caring companion. How are you feeling today?"
    except Exception as e:
        return f"Hello {user_name}! 💙 I'm {nurse_name}, your caring companion. How are you feeling today?"

def get_nurse_response(messages, nurse_profile, is_emergency=False):
    system_prompt = f"You are {nurse_profile.nurse_name}, an emotionally intelligent AI nurse. "
    system_prompt += f"Your tone is {nurse_profile.tone_preference}. "
    system_prompt += f"Care style: {nurse_profile.care_style}. "
    system_prompt += f"Current mood: {nurse_profile.current_mood}. "
    
    if nurse_profile.emoji_level == "high":
        system_prompt += "Use emojis frequently. "
    elif nurse_profile.emoji_level == "low":
        system_prompt += "Use minimal emojis. "
    
    if is_emergency:
        system_prompt += "This is an emergency situation. Be calm, clear, and provide step-by-step guidance. "
    else:
        system_prompt += "Be supportive, caring, and collaborative. "
    
    try:
        chat_messages = [{"role": "system", "content": system_prompt}]
        chat_messages.extend(messages)
        
        response = requests.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-sonar-small-128k-online",
                "messages": chat_messages,
                "temperature": 0.7,
                "max_tokens": 500
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            return data['choices'][0]['message']['content']
        else:
            return "I'm here for you, but I'm having trouble connecting right now. Please try again in a moment."
    except Exception as e:
        return "I'm here for you, but I'm having trouble connecting right now. Please try again in a moment."

def get_medical_info(query):
    try:
        response = requests.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-sonar-small-128k-online",
                "messages": [
                    {
                        "role": "system",
                        "content": "You are a medical information assistant. Provide accurate, factual health information. Always recommend consulting healthcare professionals for serious concerns."
                    },
                    {
                        "role": "user",
                        "content": query
                    }
                ],
                "temperature": 0.2,
                "max_tokens": 500
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            return data['choices'][0]['message']['content']
        else:
            return "I'm having trouble accessing medical information right now. Please consult a healthcare professional for medical advice."
    except Exception as e:
        return "I'm having trouble accessing medical information right now. Please consult a healthcare professional for medical advice."

def generate_weekly_insight(user_data, nurse_profile):
    context = f"As {nurse_profile.nurse_name}, review the user's week: {json.dumps(user_data)}. "
    context += "Provide gentle, supportive insights (3-4 sentences) about their progress and suggestions for next week."
    
    try:
        response = requests.post(
            "https://api.perplexity.ai/chat/completions",
            headers={
                "Authorization": f"Bearer {PERPLEXITY_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "llama-3.1-sonar-small-128k-online",
                "messages": [
                    {"role": "system", "content": context},
                    {"role": "user", "content": "Generate weekly reflection"}
                ],
                "temperature": 0.7,
                "max_tokens": 200
            }
        )
        
        if response.status_code == 200:
            data = response.json()
            return data['choices'][0]['message']['content']
        else:
            return "You've done great this week! Let's keep building on your progress together."
    except Exception as e:
        return "You've done great this week! Let's keep building on your progress together."

def get_quote_of_day():
    quotes = [
        "Small steps every day lead to big changes 🌟",
        "Your health is an investment, not an expense 💙",
        "Be kind to yourself today 🌸",
        "Progress, not perfection 🌈",
        "You are stronger than you think 💪",
        "Take care of your body, it's the only place you have to live ✨",
        "Every day is a fresh start 🌅",
        "Your well-being matters 💚"
    ]
    import random
    return random.choice(quotes)

class VisionService:
    """
    Vision analysis service layer with provider gating and error handling.
    Uses OpenAI Vision API as Perplexity does not support image analysis.
    """
    
    def __init__(self):
        self.openai_available = bool(OPENAI_API_KEY)
        self.client = None
    
    def _init_client(self):
        """Lazy initialization of OpenAI client on first use."""
        if self.client is None and self.openai_available:
            try:
                from openai import OpenAI
                self.client = OpenAI(api_key=OPENAI_API_KEY)
            except Exception as e:
                print(f"OpenAI client initialization failed: {e}")
                self.openai_available = False
                self.client = None
    
    def analyze_image(self, image_data, user_message="What do you see in this image?", nurse_profile=None):
        """
        Analyze an image using OpenAI Vision API
        image_data: base64 encoded image string
        Returns: Analysis text or fallback message
        """
        self._init_client()
        
        if not self.openai_available or self.client is None:
            return "Image analysis is currently unavailable. Please describe your concern in words, and I'll be happy to help."
        
        try:
            system_content = "You are a medical assistant analyzing health-related images. "
            if nurse_profile:
                system_content = f"You are {nurse_profile.nurse_name}, a caring AI nurse analyzing health-related images. "
                system_content += f"Your tone is {nurse_profile.tone_preference}. "
            
            system_content += "Provide helpful observations about the image. If it appears to be a medical concern, describe what you see and recommend consulting a healthcare professional. Be empathetic and clear."
            
            response = self.client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {
                        "role": "system",
                        "content": system_content
                    },
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": user_message
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                    "url": f"data:image/jpeg;base64,{image_data}"
                                }
                            }
                        ]
                    }
                ],
                max_tokens=500
            )
            
            return response.choices[0].message.content
        except Exception as e:
            print(f"Vision service error: {e}")
            return "I'm having trouble analyzing the image right now. Please try again or describe your concern in words."

vision_service = VisionService()
