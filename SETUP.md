# CampusCart Social Agent - Setup Guide

This guide will walk you through setting up the CampusCart Social Agent from scratch.

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- [ ] Python 3.10 or higher installed
- [ ] Node.js 18 or higher installed
- [ ] Git installed
- [ ] A code editor (VS Code recommended)
- [ ] Database access (Azure Cosmos DB for PostgreSQL or PostgreSQL)

## 🔑 Required API Keys

You'll need to obtain API keys from the following services:

### 1. OpenAI API Key
1. Go to https://platform.openai.com/
2. Sign up or log in
3. Navigate to API Keys section
4. Create a new secret key
5. Save it securely (you won't see it again)

### 2. Twitter/X API (v2)
1. Go to https://developer.twitter.com/
2. Create a developer account
3. Create a new app
4. Generate API keys and tokens:
   - API Key and Secret
   - Access Token and Secret
   - Bearer Token
5. Set permissions to "Read and Write"

### 3. Facebook/Instagram API
1. Go to https://developers.facebook.com/
2. Create a Facebook app
3. Add Instagram Basic Display or Instagram Graph API
4. Get:
   - Facebook Page Access Token
   - Facebook Page ID
   - Instagram Business Account ID
   - Instagram Access Token
5. Note: Instagram requires a Business account

### 4. LinkedIn API
1. Go to https://www.linkedin.com/developers/
2. Create an app
3. Request access to Marketing Developer Platform
4. Generate access token
5. Get your Organization ID

## 🗄️ Database Setup

### Option A: Azure Cosmos DB for PostgreSQL

1. Go to Azure Portal
2. Create a new Azure Cosmos DB for PostgreSQL resource
3. Note your connection string:
   ```
   postgresql+asyncpg://username:password@hostname:5432/database
   ```

### Option B: Local PostgreSQL

1. Install PostgreSQL:
   ```bash
   # Ubuntu/Debian
   sudo apt install postgresql
   
   # macOS
   brew install postgresql
   ```

2. Create database:
   ```bash
   psql -U postgres
   CREATE DATABASE campuscart_social;
   CREATE USER campuscart WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE campuscart_social TO campuscart;
   ```

3. Connection string:
   ```
   postgresql+asyncpg://campuscart:your_password@localhost:5432/campuscart_social
   ```

## 🔧 Step-by-Step Installation

### Step 1: Clone and Setup Backend

```bash
# Navigate to project
cd my-agent/backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure Backend Environment

```bash
# Copy example environment file
cp .env.example .env

# Edit .env file with your values
nano .env  # or use your preferred editor
```

Fill in your `.env` file:
```env
# Database
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db

# OpenAI
OPENAI_API_KEY=sk-...

# Twitter/X
TWITTER_API_KEY=...
TWITTER_API_SECRET=...
TWITTER_ACCESS_TOKEN=...
TWITTER_ACCESS_TOKEN_SECRET=...
TWITTER_BEARER_TOKEN=...

# Facebook/Instagram
FACEBOOK_ACCESS_TOKEN=...
FACEBOOK_PAGE_ID=...
INSTAGRAM_ACCESS_TOKEN=...
INSTAGRAM_BUSINESS_ACCOUNT_ID=...

# LinkedIn
LINKEDIN_ACCESS_TOKEN=...
LINKEDIN_ORGANIZATION_ID=...

# Security
SECRET_KEY=your-random-secret-key-here
CORS_ORIGINS=http://localhost:3000
```

### Step 3: Initialize Database

```bash
# Still in backend directory with venv activated
python -m app.init_db
```

You should see: "Database tables created successfully!"

### Step 4: Test Backend

```bash
# Start the backend server
uvicorn app.main:app --reload

# In another terminal, test it:
curl http://localhost:8000/health
# Should return: {"status":"healthy"}
```

Visit http://localhost:8000/docs to see the API documentation.

### Step 5: Setup Frontend

```bash
# Open a new terminal
cd my-agent/frontend

# Install dependencies
npm install
```

### Step 6: Configure Frontend Environment

```bash
# Copy example environment file
cp .env.local.example .env.local

# Edit with your backend URL (default is fine for local)
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
```

### Step 7: Start Frontend

```bash
# Start development server
npm run dev
```

Visit http://localhost:3000 - you should see the CampusCart Social Agent dashboard!

## ✅ Verification Steps

1. **Backend Health Check**
   ```bash
   curl http://localhost:8000/health
   ```

2. **API Documentation**
   - Visit http://localhost:8000/docs
   - Try the "GET /api/posts" endpoint

3. **Frontend Loading**
   - Visit http://localhost:3000
   - Check that all pages load (Overview, Drafts, Scheduler, Settings)

4. **Generate Test Post**
   - Click "Generate Posts" button
   - Select a platform (e.g., Twitter)
   - Set 1 variation
   - Click Generate
   - Check if posts appear in Drafts

## 🐛 Troubleshooting

### Backend Issues

**"Module not found" error**
```bash
# Make sure venv is activated and dependencies installed
pip install -r requirements.txt
```

**Database connection error**
- Verify DATABASE_URL in .env
- Check if PostgreSQL is running
- Test connection with: `psql -U username -d database`

**OpenAI API error**
- Verify OPENAI_API_KEY is correct
- Check you have credits: https://platform.openai.com/usage

### Frontend Issues

**"Cannot connect to backend"**
- Verify backend is running on port 8000
- Check NEXT_PUBLIC_API_URL in .env.local
- Look at browser console for CORS errors

**Styling not working**
```bash
# Rebuild Tailwind
npm run dev
```

**TypeScript errors**
```bash
# Clear cache and reinstall
rm -rf node_modules .next
npm install
```

## 🚀 Next Steps

1. **Customize Content**
   - Edit prompts in `backend/app/services/generator.py`
   - Adjust tone and style for your brand

2. **Configure Platforms**
   - Go to Settings page
   - Enable/disable platforms
   - Set posting frequency

3. **Generate Your First Posts**
   - Click "Generate Posts"
   - Review in Drafts
   - Approve your favorites
   - Watch them appear in Scheduler

4. **Test Posting** (Optional)
   - Start with Twitter (easiest to test)
   - Create a test post
   - Approve it and schedule for immediate posting
   - Check your Twitter account!

## 📞 Getting Help

- Check the main README.md
- Review API docs at http://localhost:8000/docs
- Check backend logs for errors
- Check browser console for frontend errors

## 🎉 You're Ready!

Your CampusCart Social Agent is now set up and ready to create amazing social media content!

Start by generating some test posts and exploring the features.
