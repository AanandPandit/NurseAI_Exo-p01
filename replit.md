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
- ✅ **First-Aid Co-Assist** - AI chat with emergency mode (text-only, Perplexity-powered)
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
│   ├── nav.html          # Navigation bar with animated nurse avatar
│   ├── landing.html
│   ├── onboarding.html    # Now displays 10 actual avatar images
│   ├── dashboard.html     # Waving hand animation + nurse avatar
│   ├── planner.html       # Congratulations GIF on completion
│   ├── first_aid.html     # Markdown-formatted nurse responses
│   ├── medical_history.html
│   ├── reflection.html
│   └── settings.html      # Displays nurse avatar
├── static/
│   ├── css/
│   │   ├── animations.css  # Heartbeat & celebration animations
│   │   ├── theme.css       # Light/dark theme support
│   │   ├── tour.css        # Onboarding tour styles
│   │   └── help.css        # Help center styles
│   ├── js/
│   │   ├── app.js          # Client-side utilities
│   │   ├── theme.js        # Theme switcher logic
│   │   ├── tour.js         # Interactive tour
│   │   └── help.js         # Help center modal
│   └── assets/            # ✅ INTEGRATED ASSETS
│       ├── nurse/
│       │   ├── avatars/   # ✅ 10 avatar PNG images (avatar-1.png to avatar-10.png)
│       │   ├── animations/# ✅ GIF animations: breathing, congratulations, glitter-sparkle, 
│       │   │              #    heart-beat, thumbs-up, waving-hand
│       │   └── feelings/  # (Reserved for 10 emotion animations)
│       ├── sounds/        # (Reserved for audio assets)
│       └── icons/         # (Reserved for custom icons)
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

### Perplexity-Only Architecture

**Perplexity AI (Exclusive AI Engine)**
- ✅ **Fully configured and working**
- Used for: ALL AI features in the application
  - Personalized greetings
  - Nurse chat responses
  - Medical information queries
  - Weekly insights and reflections
  - Symptom analysis
- Model: sonar (Perplexity's lightweight, cost-effective model)
- API Key: `PERPLEXITY_API_KEY` (user-provided via Replit Secrets)

**OpenAI Removed**
- ❌ OpenAI completely removed from codebase
- ❌ Image analysis feature removed (Perplexity doesn't support vision)
- ✅ Users can describe symptoms/concerns in text instead

## Environment Variables
- `DATABASE_URL` - PostgreSQL connection (auto-configured)
- `SESSION_SECRET` - Flask session secret (auto-configured)
- `PERPLEXITY_API_KEY` - Perplexity API key (user-provided) **REQUIRED**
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

### Latest Update - Asset Integration & Animation System
- ✅ **Integrated 10 Nurse Avatar Images** - Onboarding now displays actual PNG avatars
  - Avatar selection with hover effects and visual feedback
  - All templates (nav, dashboard, planner, settings) display actual avatar images
  - Replaced material icon placeholders with real avatars throughout app
  
- ✅ **Animated Assets Throughout Application**
  - **Navigation Bar**: Nurse avatar with CSS heartbeat animation (1.5s pulse)
  - **Dashboard**: Waving hand GIF on greeting + large nurse avatar with heartbeat
  - **Planner**: Congratulations GIF overlay (3s duration) when completing routines
  - **First-Aid**: Markdown-formatted AI responses with purple headers and proper formatting
  
- ✅ **Available Animations Ready to Use**
  - breathing.gif - For calm/relaxed states
  - congratulations.gif - ✅ Used in planner on routine completion
  - glitter-sparkle.gif - Ready for celebrations
  - heart-beat.gif - Available for special moments
  - thumbs-up.gif - Ready for positive feedback
  - waving-hand.gif - ✅ Used in dashboard greeting

### Previous Update - Google Material Icons Integration
- ✅ **Replaced all emoji icons with Google Material Icons** - Professional, scalable icon system
  - Navigation icons: dashboard, notifications, medical_services, folder_open
  - Theme toggle: light_mode, dark_mode, brightness_auto
  - Profile menu: settings, auto_stories, language, logout
  - Nurse avatars: favorite (heart), star, local_florist (flower), auto_awesome (sparkle), wb_sunny (sun)
  - Mood indicators: sentiment icons with color coding
  - All icons scale perfectly on all devices
  
- ✅ **Responsive Navbar** - Icons + text on desktop, icons-only on mobile/tablet
  - Desktop (>1024px): Shows icon + text for all nav items
  - Tablet/Mobile (≤1024px): Shows icons only for compact navigation
  
- ✅ **Fixed Profile Dropdown Z-Index** - Dropdown now appears in front of all elements
  - Increased z-index from 1000 to 10000
  - Profile container z-index set to 9999
  - Dropdown always appears on top when clicked

### Complete Perplexity Migration & UX Overhaul
- ✅ **Removed OpenAI Completely** - Now uses ONLY Perplexity API for all AI features
  - Removed all OpenAI imports, dependencies, and API calls
  - Removed image upload feature (Perplexity doesn't support vision)
  - Cleaned up pyproject.toml and ai_helpers.py
  - Only requires `PERPLEXITY_API_KEY` environment variable

- ✅ **Fixed Theme System** - Complete dark mode consistency
  - All elements now properly respect theme variables
  - Tour tooltips work correctly in dark mode
  - Navbar, cards, buttons, forms all theme-aware
  - No more light/dark mode mixing

- ✅ **Redesigned Navigation** - Profile dropdown menu
  - Main navbar shows only: Dashboard | Reminders | First-Aid | Medical History
  - Profile avatar dropdown contains: Settings, Reflections, Language selector, Logout
  - Integrated theme switcher and help button
  - Fully responsive design

- ✅ **Onboarding Validation** - Mandatory field validation
  - Client-side validation with inline error messages
  - Server-side validation with proper error handling
  - Required fields: Name, Gender, DOB, Contact, Address, Emergency Contact, Nurse Name
  - Clear red asterisks and error feedback

### Previous Enhancements
- ✅ **Fixed database schema** - Added missing columns (current_emotion, tour_completed)
- ✅ **Fixed Perplexity API error** - Updated deprecated model name to "sonar"
- ✅ **Implemented 10-Emotion Nurse Feelings System** - Complete emotional intelligence
- ✅ **Interactive Onboarding Tour** - Step-by-step tooltips with persistence
- ✅ **Theme Switcher** - Light/Dark/Auto modes with localStorage
- ✅ **Help Center Modal** - FAQs, feature guide, and tour replay

## Pending Enhancements

1. Create/upload 10 emotion-specific GIF animations for the feelings system
2. Integrate breathing.gif, thumbs-up.gif, glitter-sparkle.gif into appropriate contexts
3. Add voice response capabilities
4. Implement data export functionality
5. Add streak tracking with badges and visual rewards

## Asset Integration Details

### Nurse Avatars (10 PNG Images)
All avatars are stored in `static/assets/nurse/avatars/` and displayed throughout the app:
- **avatar-1.png through avatar-10.png** - High-quality nurse character images
- **Usage**: Onboarding selection, navigation bar, dashboard, planner sidebar, settings
- **Display**: Rounded circles with CSS heartbeat animations matching nurse mood
- **Database**: Stored as filename string (e.g., "avatar-5.png") in `nurse_profiles.nurse_avatar`

### Animations (6 GIF Files)
Stored in `static/assets/nurse/animations/`:
1. **waving-hand.gif** - ✅ Dashboard greeting (10px × 10px inline)
2. **congratulations.gif** - ✅ Planner routine completion (64px × 64px overlay, 3s)
3. **heart-beat.gif** - Available for special moments
4. **breathing.gif** - Ready for calm/meditation features
5. **thumbs-up.gif** - Ready for positive feedback
6. **glitter-sparkle.gif** - Ready for celebrations

### Animation System
- **Heartbeat Classes**: `.heartbeat-normal`, `.heartbeat-fast`, `.heartbeat-slow` (CSS keyframes)
- **Celebration Overlay**: Full-screen centered GIF with 3-second auto-dismiss
- **Responsive Sizing**: All avatars scale properly on mobile/tablet/desktop

## User Preferences
- UI Style: Gen-Z vibecoding with emojis, gradients, micro-interactions
- Animation: Lifelike heartbeat and breathing effects
- Tone: Warm, supportive, non-judgmental
- Goal: Create genuine attachment, not just usage
