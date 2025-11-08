# NurseAI - Your Living AI Health Companion

## Overview
NurseAI is a full-stack emotionally intelligent AI co-care health companion designed to foster a genuine human-AI partnership for health and wellness. Built with Flask, PostgreSQL, and Perplexity AI, it evolves with the user, offering personalized support and tracking. The project's ambition is to create an AI that feels alive and deeply integrated into the user's health journey, providing a personalized health journey with market potential in AI-driven wellness.

## User Preferences
- UI Style: Gen-Z vibecoding with emojis, gradients, micro-interactions
- Animation: Lifelike heartbeat and breathing effects
- Tone: Warm, supportive, non-judgmental
- Goal: Create genuine attachment, not just usage

## System Architecture
NurseAI utilizes a Flask backend with PostgreSQL for data persistence. The frontend is built with HTML templates and JavaScript, emphasizing dynamic and emotionally adaptive UI/UX.

**UI/UX Decisions & Design Patterns:**
- **Living Navigation:** Animated nurse avatar with heartbeat pulse and emotional reactions.
- **Emotionally Adaptive Dashboard:** Personalized greetings, mood check-ins, Co-Care Score, and dynamic UI theming based on user and nurse emotional states.
- **10-Emotion Nurse Feelings System:** Nurse displays detailed emotions (Happy, Proud, Worried, Sad, Energetic, Frustrated, Calm, Sleepy, Excited, Disappointed) triggered by user behavior, each with associated physiological responses and contextual messages.
- **Animated Assets:** Integration of various GIFs for micro-interactions and celebrations, alongside Google Material Icons for professional iconography.
- **Responsive Design:** Optimized for desktop, tablet, and mobile experiences.
- **Co-Created Onboarding:** Interactive profile setup, nurse naming, avatar selection (10 distinct avatars), and preference setting.
- **Co-Care Planner:** Routine management with duration tracking, expanded categories, browser notifications, and celebration animations on task completion.
- **First-Aid Co-Assist:** AI chat with quick tips UI for common symptoms and Markdown-formatted responses.
- **Co-Reflection & Growth:** Weekly journal with AI insights and preference learning.
- **Dashboard Redesign:** Includes 7-day analytics chart, dynamic heart-beat animation, and a 10-scale nurse mode display, all in a compact, no-scroll layout.
- **Centralized Z-Index Hierarchy:** Global CSS variable system for consistent layering of all UI components, eliminating stacking conflicts.
- **Enhanced Onboarding Tour:** Improved overlay visibility, pulsing highlights, directional tooltip arrows, and better styling for navigation.
- **Emotion Selection Popup:** Animated modal for emotion selection with enhanced styling, dark mode support, and proper stacking.

**Technical Implementations:**
- **Replit Authentication:** Supports login via Google, GitHub, or email/password.
- **Database Schema:** Includes tables for users, nurse profiles, moods, routines, medical history, reflections, and chat messages, with routine duration and reminders.
- **Personality Engine:** Nurse's mood, energy, and heartbeat adapt based on user behavior and care patterns.
- **Browser Notification System:** Utilizes Web Audio API for programmatic sound generation for routine reminders, and integrates with native browser notifications when the tab is hidden.
- **Client-side & Server-side Validation:** Ensures data integrity for all user inputs.
- **AI-Powered Improvement Suggestions:** After emotion selection, AI generates 3-4 personalized tips displayed in an animated modal.
- **Smart Reminder Pop-up System:** Automatic reminder detection with 15-minute snooze functionality, musical chime sound notifications, and one-click routine completion.
- **Clean AI Responses:** Citation markers are removed from all Perplexity AI responses for a more natural reading experience.
- **Reminder Bell Icon:** A live, animated bell icon in the navbar indicates the count of upcoming reminders, updating in real-time.

## External Dependencies
- **Perplexity AI:** Exclusively used for all AI features (personalized greetings, chat responses, medical information, weekly insights, symptom analysis).
  - Model: `sonar`
  - API Key: `PERPLEXITY_API_KEY` (user-provided via Replit Secrets)
- **PostgreSQL:** Primary database for all application data.
- **Replit Auth:** Integrated for user authentication.
- **marked.js:** Used for rendering Markdown in chat messages.