# NurseAI - Your Living AI Health Companion

## Overview
NurseAI is a full-stack emotionally intelligent AI co-care health companion that feels alive and evolves with the user. Built with Flask, PostgreSQL, and Perplexity AI, it creates a genuine human-AI partnership for health and wellness.

## Current Status
✅ **Application is fully built and running on port 5000**
✅ **All AI features now powered by Perplexity API**
✅ **10-Emotion Nurse Feelings System implemented**

### Core Features Implemented
- ✅ **Replit Authentication** - Login with Google, GitHub, or email/password
- ✅ **Co-Created Onboarding** - Profile setup, nurse naming, avatar selection, preference setting
- ✅ **Living Navigation** - Animated nurse avatar with heartbeat pulse and emotional reactions
- ✅ **Emotionally Adaptive Dashboard** - Mood check-in, personalized greetings, Co-Care Score
- ✅ **10-Emotion Nurse Feelings System** - Nurse displays detailed emotions with labels, descriptions, and behavioral triggers
- ✅ **Co-Care Planner** - Routine management with celebration animations
- ✅ **First-Aid Co-Assist** - AI chat with emergency mode and image upload capability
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
├── ai_helpers.py          # Perplexity AI functions
├── emotions.py            # 10-emotion system with triggers and behaviors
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
├── static/
│   ├── css/animations.css  # Heartbeat & celebration animations
│   ├── js/app.js          # Client-side utilities
│   └── assets/            # Asset folder structure for future enhancements
│       ├── nurse/
│       │   ├── avatars/   # Avatar options
│       │   ├── animations/# Nurse interaction animations
│       │   └── feelings/  # 10 emotion GIFs/animations
│       ├── sounds/        # Audio assets
│       └── icons/         # UI icons
```

## Database Schema
- **users** - User profiles with onboarding data
- **oauth** - Authentication tokens (Replit Auth)
- **nurse_profiles** - Nurse personality, mood, energy, heartbeat, **current_emotion**
- **user_moods** - Daily mood tracking
- **routines** - Health routines (medicine, hydration, sleep, etc.)
- **routine_completions** - Completion tracking
- **medical_history** - Medical records with file uploads
- **weekly_reflections** - Co-reflection journals
- **chat_messages** - First-aid conversation history

## 10-Emotion Nurse Feelings System

The nurse displays one of 10 distinct emotional states based on user behavior:

1. **Happy** 😊 - User completes tasks regularly
2. **Proud** 🎉 - User maintains multi-day streaks
3. **Worried** 😟 - User misses 3+ routines in a row
4. **Sad** 😢 - User reports negative mood multiple times
5. **Energetic** ⚡ - High user engagement and activity
6. **Frustrated** 😤 - User consistently ignores health advice
7. **Calm** 😌 - Balanced routine completion
8. **Sleepy** 😴 - Low engagement or late night activity
9. **Excited** 🤩 - User starts new health goals or routines
10. **Disappointed** 😞 - User breaks a long streak

Each emotion includes:
- Emoji visualization
- Descriptive label
- Contextual message
- Behavioral trigger explanation
- Associated heartbeat speed and energy level

## AI Integration Status

### Hybrid Architecture (Perplexity + OpenAI Vision)

**Perplexity AI (Primary Text AI Engine)**
- ✅ **Fully configured and working**
- Used for: Personalized greetings, nurse responses, weekly insights, medical information
- Model: sonar (lightweight, cost-effective model)
- Handles: All text-based AI features

**OpenAI Vision (Image Analysis)**
- ✅ **Active for vision capabilities only**
- Used for: Image analysis in First-Aid chat
- Model: gpt-4o
- Reason: Perplexity API does not support image/vision analysis
- Implementation: VisionService class with lazy initialization, provider gating, and graceful degradation
- Handles: Medical image analysis with nurse personality integration

## Environment Variables
- `DATABASE_URL` - PostgreSQL connection (auto-configured)
- `SESSION_SECRET` - Flask session secret (auto-configured)
- `PERPLEXITY_API_KEY` - Perplexity API key (user-provided)
- `OPENAI_API_KEY` - OpenAI API key for vision analysis (user-provided)
- `REPL_ID` - Replit project ID (auto-configured)

## Key Features

### Emotional Intelligence
- **10-emotion system** with smart triggers based on user patterns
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

## Recent Changes (Nov 8, 2025)

### Bug Fixes (Latest Session)
- ✅ **Fixed database schema** - Added missing columns (current_emotion, tour_completed, image_path)
- ✅ **Fixed Perplexity API error** - Updated deprecated model name from llama-3.1-sonar-small-128k-online to sonar
- ✅ **Fixed JavaScript timing issue** - Moved tour initialization to proper script block to prevent "startTourIfNeeded is not defined" error
- ✅ Fixed logout error - Added null check for replit.token to prevent AttributeError

### Major Enhancements
- ✅ **Hybrid AI Architecture** - Perplexity for text chat, OpenAI Vision for image analysis
- ✅ **Created Asset Folder Structure** - Organized folders for avatars, animations, feelings, sounds, and icons
- ✅ **Implemented 10-Emotion Nurse Feelings System** - Complete emotional intelligence with labels, descriptions, and triggers
- ✅ **Interactive Onboarding Tour** - Step-by-step tooltips with persistent completion tracking
- ✅ **Theme Switcher** - Light/Dark/Auto modes with localStorage persistence
- ✅ **Help Center Modal** - FAQs, feature guide, and tour replay
- ✅ **Image Upload for First-Aid** - Medical image analysis with OpenAI Vision

### Technical Improvements
- Added `current_emotion` and `tour_completed` fields to database
- Created `emotions.py` module with emotion logic and determination algorithm
- Implemented VisionService class with lazy initialization and error handling
- Added server-side image validation (size, type, MIME checking)
- Images stored to disk (static/uploads/chat_images/) with path references in database
- Enhanced dashboard UI to display full emotion information
- **Integrated navbar** - Moved theme switcher and help button into navbar for better UX
- **Language selector in navbar** - Added quick access to switch between English and Hindi
- **Responsive navbar** - All items scale properly on mobile devices

## Pending Enhancements

1. Populate asset folders with actual GIF/SVG animations for emotions
2. Add voice response capabilities
3. Implement data export functionality
4. Add streak tracking with badges

## Next Steps

1. Populate asset folders with actual GIF/SVG animations for emotions
2. Add interactive onboarding tour with tooltips
3. Implement theme switcher and help center
4. Add image upload capability to First-Aid section
5. Consider voice response capabilities
6. Implement data export functionality
7. Add streak tracking with badges

## User Preferences
- UI Style: Gen-Z vibecoding with emojis, gradients, micro-interactions
- Animation: Lifelike heartbeat and breathing effects
- Tone: Warm, supportive, non-judgmental
- Goal: Create genuine attachment, not just usage
