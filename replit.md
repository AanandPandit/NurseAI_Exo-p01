# NurseAI - Your Living AI Health Companion

## Overview
NurseAI is a full-stack emotionally intelligent AI co-care health companion designed to foster a genuine human-AI partnership for health and wellness. Built with Flask, PostgreSQL, and Perplexity AI, it evolves with the user, offering personalized support and tracking. The project's ambition is to create an AI that feels alive and deeply integrated into the user's health journey.

## User Preferences
- UI Style: Gen-Z vibecoding with emojis, gradients, micro-interactions
- Animation: Lifelike heartbeat and breathing effects
- Tone: Warm, supportive, non-judgmental
- Goal: Create genuine attachment, not just usage

## System Architecture
NurseAI utilizes a Flask backend with PostgreSQL for data persistence. The frontend is built with HTML templates and JavaScript, emphasizing dynamic and emotionally adaptive UI/UX.

**UI/UX Decisions & Design Patterns:**
- **Living Navigation:** Animated nurse avatar with heartbeat pulse and emotional reactions.
- **Emotionally Adaptive Dashboard:** Personalized greetings, mood check-ins, and a Co-Care Score.
- **10-Emotion Nurse Feelings System:** Nurse displays detailed emotions (Happy, Proud, Worried, Sad, Energetic, Frustrated, Calm, Sleepy, Excited, Disappointed) triggered by user behavior, each with associated heartbeat speed, energy level, and contextual messages.
- **Dynamic UI Theming:** UI theme adapts based on user mood input and nurse emotional state.
- **Animated Assets:** Integration of various GIFs (waving-hand, congratulations, heart-beat) for micro-interactions and celebrations.
- **Google Material Icons:** Used for professional and scalable iconography across the application.
- **Responsive Design:** Optimized for desktop, tablet, and mobile experiences with adaptive navigation.
- **Co-Created Onboarding:** Interactive profile setup, nurse naming, avatar selection (10 distinct avatars), and preference setting.
- **Co-Care Planner:** Routine management with duration tracking, expanded categories, browser notifications, and celebration animations on task completion.
- **First-Aid Co-Assist:** AI chat with quick tips UI for common symptoms and Markdown-formatted responses.
- **Co-Reflection & Growth:** Weekly journal with AI insights and preference learning.
- **Dashboard Redesign:** Includes 7-day analytics chart, dynamic heart-beat animation, and a 10-scale nurse mode display, all in a compact, no-scroll layout.

**Technical Implementations:**
- **Replit Authentication:** Supports login via Google, GitHub, or email/password.
- **Database Schema:** Includes tables for users, nurse profiles, moods, routines, medical history, reflections, and chat messages, with recent enhancements for routine duration and reminders.
- **Personality Engine:** Nurse's mood, energy, and heartbeat adapt based on user behavior and care patterns.
- **Browser Notification System:** Utilizes Web Audio API for programmatic sound generation (beep, buzz, chime, fanfare) for routine reminders.
- **Client-side & Server-side Validation:** Ensures data integrity for onboarding and other user inputs.

## External Dependencies
- **Perplexity AI:** Exclusively used for all AI features, including personalized greetings, chat responses, medical information, weekly insights, and symptom analysis.
  - Model: `sonar`
  - API Key: `PERPLEXITY_API_KEY` (user-provided via Replit Secrets)
- **PostgreSQL:** Primary database for all application data.
- **Replit Auth:** Integrated for user authentication.
- **marked.js:** Used for rendering Markdown in chat messages.
## Latest Feature Updates (Nov 8, 2025 - Part 2)

### 1. Dashboard Emotion Selection System
- ✅ **"How Are You Feeling Today?" Section**
  - 10 emotion buttons with Material Icons and text labels
  - Emotions: Happy, Sad, Anxious, Calm, Energetic, Tired, Frustrated, Excited, Worried, Content
  - Interactive hover effects with elevation and gradient backgrounds
  - Click animation with visual feedback
  
- ✅ **Human-like Nurse Emotional Responses**
  - Nurse adapts mood, energy level, and heartbeat based on user's emotion
  - Personalized empathetic messages for each emotion:
    - Happy: Nurse becomes joyful (85 energy, fast heartbeat)
    - Sad: Nurse shows concern (55 energy, slow heartbeat)
    - Anxious: Nurse offers reassurance (65 energy, fast heartbeat)
    - Calm: Nurse becomes peaceful (70 energy, slow heartbeat)
    - Energetic: Nurse gets excited (95 energy, fast heartbeat)
    - Tired: Nurse becomes sleepy (40 energy, slow heartbeat)
    - Frustrated: Nurse shows understanding (60 energy, fast heartbeat)
    - Excited: Nurse shares excitement (90 energy, fast heartbeat)
    - Worried: Nurse offers support (50 energy, normal heartbeat)
    - Content: Nurse feels satisfied (75 energy, normal heartbeat)
  - Creates genuine emotional connection between user and AI companion

### 2. Clean AI Responses (Citation Removal)
- ✅ **Removed Citation Markers from All AI Responses**
  - Strips [1], [2], [3] citation markers from Perplexity API responses
  - Applied to all AI functions:
    - Dashboard personalized greetings
    - First-aid chat responses
    - Medical information queries
    - Weekly reflection insights
  - Preserves all formatting: newlines, indentation, markdown structure
  - Makes responses more human-readable and natural
  - Implemented via `remove_citations()` helper function in ai_helpers.py

### 3. Enhanced Tour Visibility
- ✅ **Dramatically Improved Onboarding Tour Appearance**
  - Darker backdrop (85% opacity) for better element contrast
  - Pulsing highlight animation on focused tour elements
  - Gradient tooltip backgrounds:
    - Light mode: White to light purple gradient
    - Dark mode: Dark gray to purple gradient
  - Enhanced typography:
    - Larger, bolder titles (1.35rem, weight 800)
    - Text shadows for better readability
    - Improved body text size (1.05rem) and line height
  - Better button styling:
    - Gradient backgrounds with shadows
    - Hover effects with elevation
    - Clear visual hierarchy (Skip, Previous, Next)
  - Full light/dark theme support with optimized colors
  - Improved spacing and padding throughout tour tooltips

### 4. Responsive Mobile Design (Nov 8, 2025 - Part 3)
- ✅ **Fixed Dual-Scroll Issue**
  - Removed `h-screen overflow-hidden` from outer wrapper
  - Eliminated `overflow-y-auto` from nested containers (main content and sidebar)
  - Implemented single body-level scrolling for clean mobile experience
  - Changed outer wrapper to `min-h-screen` with bottom padding
  
- ✅ **Responsive Grid Breakpoints**
  - **Emotion Buttons:** `grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5`
    - 2 columns on mobile (< 640px)
    - 3 columns on small tablets (640-768px)
    - 4 columns on medium tablets (768-1024px)
    - 5 columns on desktop (1024px+)
  - **Stats Grid:** `grid-cols-1 sm:grid-cols-2 lg:grid-cols-4`
    - Single column on very narrow devices (< 640px)
    - 2 columns on mobile/tablet (640-1024px)
    - 4 columns on desktop (1024px+)
  
- ✅ **Touch-Optimized Emotion Buttons**
  - Responsive button sizing:
    - Mobile: 80px min-height, 0.5rem padding, 2rem icons
    - Desktop: 100px min-height, 0.75rem padding, 3rem icons
  - Reduced hover transforms on mobile (scale 1.02 vs 1.05) for better touch experience
  - Responsive text labels: `text-xs sm:text-sm` for improved legibility
  - Maintains 44px+ touch targets for accessibility
  
- ✅ **Mobile Layout Optimization**
  - Sidebar automatically stacks below main content on small screens
  - Responsive padding adjustments throughout (p-4 sm:p-5)
  - Responsive heading sizes (text-base sm:text-lg)
  - Analytics chart remains readable on all screen sizes
  - No horizontal scrolling required on any device
