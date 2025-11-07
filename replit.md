# NurseAI - Your Living AI Health Companion

## Overview
NurseAI is a full-stack emotionally intelligent AI co-care health companion that feels alive and evolves with the user. Built with Flask, PostgreSQL, OpenAI, and Perplexity AI, it creates a genuine human-AI partnership for health and wellness.

## Current Status
✅ **Application is fully built and running on port 5000**

### Core Features Implemented
- ✅ **Replit Authentication** - Login with Google, GitHub, or email/password
- ✅ **Co-Created Onboarding** - Profile setup, nurse naming, avatar selection, preference setting
- ✅ **Living Navigation** - Animated nurse avatar with heartbeat pulse and emotional reactions
- ✅ **Emotionally Adaptive Dashboard** - Mood check-in, personalized greetings, Co-Care Score
- ✅ **Co-Care Planner** - Routine management with celebration animations
- ✅ **First-Aid Co-Assist** - AI chat with emergency mode (OpenAI + Perplexity)
- ✅ **Medical History** - File upload/view with reflective notes
- ✅ **Co-Reflection & Growth** - Weekly journal with AI insights and preference learning
- ✅ **Settings** - Profile editing, language selection (English/Hindi)
- ✅ **Nurse Personality Engine** - Adapts mood, energy, heartbeat based on user behavior
- ✅ **Dynamic UI Theming** - Changes based on user mood and nurse emotional state
- ✅ **Heartbeat Animations** - Speed varies (fast/normal/slow) based on engagement

## Project Structure
```
.
├── app.py                 # Flask app initialization & database setup
├── models.py              # Database models (User, NurseProfile, Routines, etc.)
├── routes.py              # All API routes and page handlers
├── replit_auth.py         # Replit Auth integration
├── ai_helpers.py          # OpenAI & Perplexity AI functions
├── main.py                # Application entry point
├── templates/             # HTML templates
│   ├── base.html
│   ├── landing.html
│   ├── onboarding.html
│   ├── dashboard.html
│   ├── planner.html
│   ├── first_aid.html
│   ├── medical_history.html
│   ├── reflection.html
│   └── settings.html
└── static/
    ├── css/animations.css  # Heartbeat & celebration animations
    └── js/app.js          # Client-side utilities
```

## Database Schema
- **users** - User profiles with onboarding data
- **oauth** - Authentication tokens (Replit Auth)
- **nurse_profiles** - Nurse personality, mood, energy, heartbeat
- **user_moods** - Daily mood tracking
- **routines** - Health routines (medicine, hydration, sleep, etc.)
- **routine_completions** - Completion tracking
- **medical_history** - Medical records with file uploads
- **weekly_reflections** - Co-reflection journals
- **chat_messages** - First-aid conversation history

## AI Integration Status

### OpenAI (gpt-5)
- ✅ Code implemented with fallback messages
- ⚠️ **API key has insufficient quota** - Add credits at https://platform.openai.com/billing
- Used for: Personalized greetings, nurse responses, weekly insights

### Perplexity AI
- ✅ Fully configured and working
- Used for: Factual medical information in First-Aid Co-Assist

**Note:** The app works with graceful fallback messages when OpenAI quota is exceeded. To enable full AI features, add credits to your OpenAI account.

## Environment Variables
- `DATABASE_URL` - PostgreSQL connection (auto-configured)
- `SESSION_SECRET` - Flask session secret (auto-configured)
- `OPENAI_API_KEY` - OpenAI API key (user-provided)
- `PERPLEXITY_API_KEY` - Perplexity API key (user-provided)
- `REPL_ID` - Replit project ID (auto-configured)

## Key Features

### Emotional Intelligence
- Nurse mood changes based on user care patterns
- Energy level increases when routines are completed
- Heartbeat speed varies (fast/normal/slow) based on context
- UI theme adapts to user's mood input

### Collaborative Experience
- User teaches nurse preferences (emoji level, strictness, tone)
- Weekly co-reflection where both user and AI contribute
- Nurse personality evolves over time based on user feedback
- Co-Care Score reflects relationship health

### Living Animations
- Heartbeat pulse on nurse avatar
- Celebration effects when completing tasks
- Mood-responsive expressions
- Smooth transitions and micro-interactions

## Recent Changes (Nov 7, 2025)
- Created complete Flask application with all core features
- Implemented database schema with SQLAlchemy
- Integrated Replit Auth for authentication
- Built all frontend templates with Tailwind CSS
- Added heartbeat animations and emotional theming
- Configured OpenAI and Perplexity AI integrations
- Set up graceful fallback messages for AI features

## Next Steps
1. Add credits to OpenAI account to enable full AI features
2. Consider adding voice response capabilities
3. Implement data export functionality
4. Add more granular nurse personality customization
5. Create shareable First-Aid Summary Cards
6. Implement streak tracking with badges

## User Preferences
- UI Style: Gen-Z vibecoding with emojis, gradients, micro-interactions
- Animation: Lifelike heartbeat and breathing effects
- Tone: Warm, supportive, non-judgmental
- Goal: Create genuine attachment, not just usage
