# SmartEDU - Vercel Deployment Guide

## Project Structure for Vercel

```
/api              - Serverless functions (Vercel)
/frontend         - Static files (HTML, CSS, JS)
/backend          - Business logic and models
vercel.json       - Vercel configuration
requirements.txt  - Python dependencies
```

## Deployment Instructions

### 1. Prerequisites
- Vercel account (https://vercel.com)
- GitHub repository

### 2. Deploy to Vercel

#### Option A: Using Vercel CLI
```bash
npm i -g vercel
vercel
```

#### Option B: Using GitHub Integration
1. Push code to GitHub
2. Go to https://vercel.com/new
3. Import your GitHub repository
4. Vercel will auto-detect the Python project
5. Click Deploy

### 3. Environment Variables
Set in Vercel Dashboard:
```
GROQ_API_KEY=your_api_key_here
SECRET_KEY=your_secret_key
FLASK_ENV=production
DATABASE_URL=your_database_url (optional, uses SQLite by default)
```

### 4. Database Setup
The project uses SQLite by default, which works on Vercel's temporary filesystem.

For persistent data, you can:
- Use a cloud database (PostgreSQL, MongoDB)
- Update the DATABASE_URL in vercel.json
- Modify backend/config.py to use the cloud database

### 5. Updating Code
Simply push to GitHub, Vercel will auto-deploy.

## Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run locally
python run.py

# Access at http://localhost:5000
```

## Features
- ✅ 121 comprehensive lessons
- ✅ 8 sample books
- ✅ User authentication
- ✅ AI chatbot with Groq API support
- ✅ Content analysis tools
- ✅ Worksheet generator
- ✅ Dark/Light theme support
- ✅ Responsive design

## Tech Stack
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Backend**: Flask, SQLAlchemy
- **Database**: SQLite (can upgrade to PostgreSQL)
- **AI**: Groq API (LLaMA models)
- **Hosting**: Vercel

## Support
For issues or questions, check the documentation files in the project root.
