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
- **Collapsible Feeling Selector:** After selecting daily emotion, the selector collapses into a compact summary view with icon and text. Users can click "Change" to expand and update their feeling, with automatic database sync and nurse emotion updates.

**Technical Implementations:**
- **Replit Authentication:** Supports login via Google, GitHub, or email/password with proper session management and OAuth state cleanup on logout.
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

## Latest Feature Updates (Nov 8, 2025 - Part 6)

### 13. Enhanced Dashboard Analytics & Insights
- ✅ **Real-Time Reminder Statistics**
  - Coming reminders count (routines scheduled for later today)
  - Missed reminders count (routines with past times not completed)
  - Completed today count
  - Total routines count
  - Day streak tracking
  - Co-Care Score display
  
- ✅ **6-Stat Grid Dashboard**
  - Responsive grid layout (2 cols mobile, 3 cols tablet, 6 cols desktop)
  - Color-coded stat cards with gradients
  - Real-time calculation based on current time vs routine schedule
  - Material Icons for visual context

### 14. Planner Page Statistics
- ✅ **All-Time Completion Tracking**
  - Total completed count across all history
  - Missed today count with real-time updates
  - Visual stat cards with icons and descriptions
  
- ✅ **Enhanced Planner UI**
  - Stats cards above routine list
  - Clear visual hierarchy
  - Responsive design for all devices

### 15. Medical History View & Download
- ✅ **Full Record Viewing**
  - View modal for complete record details
  - Displays title, description, reflection, and date
  - Truncated preview in card view
  - "View Full" button for each record
  
- ✅ **JSON Export Functionality**
  - Download all medical history as JSON
  - Includes user metadata and export timestamp
  - Structured data format for backup/portability
  - "Download All" button in medical history page
  
- ✅ **API Endpoints**
  - `/api/download-medical-history` - Downloads complete history as JSON
  - `/api/view-medical-record/<id>` - Fetches individual record details
  - Proper authentication and user validation

### 16. Real-Time Reminder System Enhancement
- ✅ **Faster Alert Intervals**
  - Reduced check interval from 30s to 10s
  - More accurate time matching for reminders
  - Instant pop-up notifications when time matches
  
- ✅ **Optimized Performance**
  - Reminder checks every 10 seconds
  - Badge updates every 30 seconds (less frequent)
  - Separate intervals for different update frequencies
  - Efficient API calls with error handling
  
- ✅ **Improved User Experience**
  - Near-instant reminder alerts (within 10 seconds)
  - Precise time-based triggering
  - Better responsiveness for scheduled routines

### 17. Modal Positioning Fixes
- ✅ **Centered Modals**
  - Emotion tips modal now centered on screen
  - Removed top padding that pushed modal below navbar
  - Proper z-index using CSS variables
  - Consistent positioning across all modals

### 18. Collapsible Feeling Selector (Nov 8, 2025 - Part 7)
- ✅ **Compact Summary View**
  - After selecting emotion, full grid collapses into clean summary
  - Shows selected emotion icon with matching color
  - Displays "You're feeling [emotion]" text
  - "Change" button to re-expand and update feeling
  
- ✅ **Smart Initialization**
  - Checks for recent mood on page load
  - Auto-collapses if user already selected feeling today
  - Remembers selection without page reload
  
- ✅ **Seamless Updates**
  - Click "Change" to expand emotion grid
  - Select new emotion to update database
  - Nurse emotion/mood/energy updates automatically
  - No page reload needed - smooth UX
  
- ✅ **Emotion Mapping**
  - 10 emotions with unique icons and colors
  - Happy, Sad, Anxious, Calm, Energetic, Tired, Frustrated, Excited, Worried, Content
  - Each emotion triggers corresponding nurse response

### 19. OAuth State Mismatch Fix (Nov 8, 2025 - Part 8)
- ✅ **Session Cleanup on Logout**
  - Properly clears Flask session on logout
  - Prevents OAuth state mismatch errors
  - Enables clean re-login without errors
  
- ✅ **Error Handling**
  - Wrapped token deletion in try/except block
  - Gracefully handles missing tokens
  - Prevents crashes during logout process
  
- ✅ **API Endpoint Authentication**
  - API endpoints return 401 Unauthorized instead of redirecting
  - Prevents multiple simultaneous OAuth flows
  - Only page navigation triggers OAuth redirect
  
- ✅ **Improved Reliability**
  - Fixed login → logout → re-login flow
  - No more CSRF state mismatch errors
  - Single OAuth flow at a time
  - Seamless authentication experience

### 20. UI/UX Enhancements & Text Formatting (Nov 8, 2025 - Part 9)
- ✅ **Live Date & Time Display**
  - Real-time date/time in navbar updating every second with seconds display
  - Format: "Day, Mon DD, HH:MM:SS AM/PM" (e.g., "Fri, Nov 08, 2:30:45 PM")
  - Manual time formatting for consistency across browsers
  - Auto-updates without page reload
  
- ✅ **AI Text Formatting**
  - Markdown-like formatting for all AI-generated content
  - Supports **bold**, *italic*, line breaks, and bullet points
  - Client-side HTML conversion for safety
  - Applied to: personalized tips, weekly reflections, AI insights
  
- ✅ **Landing Page Professional Icons**
  - Replaced heart emoji with avatar-9 nurse image
  - Google Material Icons for feature cards
  - Icons: psychology (AI health companion), trending_up (health tracking), handshake (co-care partnership)
  - Consistent professional appearance
  
- ✅ **Smart Reminder Sorting**
  - Coming reminders displayed first (sorted by time)
  - Then missed reminders (past times not completed)
  - Then completed reminders
  - Only enabled reminders counted in stats
  
- ✅ **Coming Reminders Stat Card**
  - New stat card showing count of upcoming reminders
  - Only counts reminder_enabled=true routines
  - 3-column grid layout (Coming Up, Total Completed, Missed Today)
  - Real-time calculation based on current time

### 21. Real-Time Dashboard Updates & Tour Fixes (Nov 8, 2025 - Part 10)
- ✅ **Dashboard Auto-Update System**
  - New `/api/dashboard-stats` endpoint for real-time statistics
  - Auto-refreshes every 30 seconds without page reload
  - Updates all 6 stat cards: completed, coming, missed, total, streak, co-care score
  - Data-stat attributes for targeted DOM updates
  
- ✅ **Consistent Reminder Logic**
  - Unified logic across dashboard, API, and planner routes
  - All endpoints check `reminder_enabled` flag
  - Coming reminders: `routine_time > current_time` (future only)
  - Missed reminders: `routine_time <= current_time` (current or past)
  - Initial render now matches auto-update data exactly
  
- ✅ **Enhanced Tour System**
  - Automatically opens profile dropdown for reflection/settings steps
  - Closes dropdown for other tour steps
  - All tour targets now properly visible and highlightable
  - Smooth highlighting transitions
  
- ✅ **Navbar Clock Enhancement**
  - Shows seconds in real-time: "Fri, Nov 08, 12:30:45 PM"
  - Updates every second (1000ms interval)
  - Proper DOMContentLoaded initialization
  - Manual formatting for cross-browser consistency

### 22. Critical Bug Fixes (Nov 8, 2025 - Part 11)
- ✅ **Reminder Time Classification Fix**
  - Fixed past reminders incorrectly showing as "coming"
  - Changed logic: Coming = future only (`>`), Missed = current/past (`<=`)
  - Applied consistently across all 4 endpoints
  - Now accurately reflects reminder status in real-time
  
- ✅ **Fixed Navbar Positioning**
  - Changed navbar from relative to fixed at top
  - Added `fixed top-0 left-0 right-0` positioning
  - Added `pt-24` body padding to prevent content overlap
  - Navbar now stays visible when scrolling
  
- ✅ **Improved Reminder Pop-up Timing**
  - Backend: Shows reminders at exact time or within 2 minutes after
  - Frontend: Removed "once per minute" check restriction
  - Now checks every 10 seconds for accurate real-time detection
  - Reminders trigger precisely at scheduled time

### Technical Implementation Summary
- **Backend Logic**: Real-time calculations for coming/missed reminders based on current time vs scheduled times, respecting reminder_enabled flag, with consistent logic across all endpoints
- **Database Queries**: Optimized queries to fetch completion data and calculate statistics
- **Frontend Updates**: Enhanced UI with new stat displays, modals, download functionality, live datetime with seconds, AI text formatting, and auto-refreshing dashboard
- **API Integration**: New endpoints for medical history export, individual record viewing, and real-time dashboard stats
- **Performance**: Faster reminder checking (10s), optimized polling strategy (30s for stats), efficient DOM updates with data attributes
- **User Experience**: Comprehensive analytics, easy data export, instant reminder alerts, formatted AI responses, professional iconography, and seamless auto-updates
- **Text Rendering**: Client-side markdown-to-HTML conversion for AI-generated content with XSS protection
- **Code Consistency**: Unified reminder calculation logic prevents data mismatches between initial render and auto-refresh