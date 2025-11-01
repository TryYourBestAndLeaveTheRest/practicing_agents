# CampusCart Social Agent 🚀

An autonomous yet supervised social media content management system that drafts, schedules, and recommends content for CampusCart across multiple platforms (Twitter/X, Instagram, LinkedIn, Facebook).

## 🎯 Overview

CampusCart Social Agent uses AI to generate engaging social media content while keeping you in control. The system generates drafts, but you review and approve everything before it goes live.

### Key Features

- 🤖 **AI-Powered Content Generation** - OpenAI GPT-4 creates platform-optimized posts
- 👤 **Human-in-the-Loop** - Review, edit, approve, or reject all content
- 📅 **Smart Scheduling** - Automated posting at optimal times
- 📊 **Multi-Platform Support** - Twitter, Instagram, LinkedIn, Facebook
- 📈 **Analytics Dashboard** - Track engagement and performance
- ⚙️ **Configurable Settings** - Customize tone, frequency, and platforms

## 🏗️ Architecture

```
┌─────────────────────┐
│   Frontend (Next.js)│
│   - Dashboard       │
│   - Review Posts    │
│   - Schedule        │
│   - Settings        │
└──────────┬──────────┘
           │ HTTP/REST
           │
┌──────────▼──────────┐
│  Backend (FastAPI)  │
│  ┌───────────────┐  │
│  │ Generator     │  │ ◄─── OpenAI API
│  │ Scheduler     │  │
│  │ Poster        │  │ ◄─── Social Media APIs
│  │ Review        │  │
│  └───────────────┘  │
└──────────┬──────────┘
           │
┌──────────▼──────────┐
│ Azure Cosmos DB     │
│ (PostgreSQL)        │
│  - posts            │
│  - settings         │
└─────────────────────┘
```

## 📦 Components

### Backend (Python/FastAPI)
- **Generator** - AI content creation using OpenAI
- **Scheduler** - Background job scheduling with APScheduler
- **Poster** - Social media API integrations
- **Review** - Draft management and approval workflow
- **Database** - PostgreSQL via Azure Cosmos DB

### Frontend (Next.js/React)
- **Overview** - Dashboard with stats and recent activity
- **Drafts** - Review and approve AI-generated content
- **Scheduler** - Calendar view of upcoming posts
- **Settings** - Configure platforms, API keys, and preferences

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- Azure Cosmos DB for PostgreSQL (or standard PostgreSQL)
- API Keys:
  - OpenAI API key
  - Social media platform credentials

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your credentials

# Initialize database
python -m app.init_db

# Run server
uvicorn app.main:app --reload
```

Backend will run at http://localhost:8000

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Set up environment
cp .env.local.example .env.local
# Edit .env.local with your API URL

# Run development server
npm run dev
```

Frontend will run at http://localhost:3000

## 📝 Configuration

### Backend Environment Variables

```env
# Database
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db

# OpenAI
OPENAI_API_KEY=sk-...

# Twitter/X
TWITTER_BEARER_TOKEN=...
TWITTER_API_KEY=...
TWITTER_API_SECRET=...
TWITTER_ACCESS_TOKEN=...
TWITTER_ACCESS_TOKEN_SECRET=...

# Facebook/Instagram
FACEBOOK_ACCESS_TOKEN=...
FACEBOOK_PAGE_ID=...
INSTAGRAM_ACCESS_TOKEN=...
INSTAGRAM_BUSINESS_ACCOUNT_ID=...

# LinkedIn
LINKEDIN_ACCESS_TOKEN=...
LINKEDIN_ORGANIZATION_ID=...

# Security
SECRET_KEY=your-secret-key
CORS_ORIGINS=http://localhost:3000
```

### Frontend Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

Key endpoints:
- `POST /api/posts/generate` - Generate AI posts
- `GET /api/posts` - List posts with filters
- `PATCH /api/posts/{id}/status` - Approve/reject posts
- `GET /api/analytics/engagement` - Get engagement stats

## 🎨 Usage Workflow

1. **Generate Content**
   - Click "Generate Posts" in the dashboard
   - Select platforms and topics
   - AI creates multiple variations

2. **Review Drafts**
   - View generated posts in the Drafts page
   - Edit content if needed
   - Approve or reject each post

3. **Schedule Posts**
   - Approved posts appear in the Scheduler
   - View calendar of upcoming posts
   - Posts automatically publish at scheduled time

4. **Track Performance**
   - Monitor engagement in Analytics
   - See what's working across platforms
   - Adjust strategy based on data

## 🔧 Customization

### Adding New Platforms

1. **Backend** (`app/services/poster.py`):
```python
async def post_to_new_platform(self, post: Post) -> bool:
    # Implement posting logic
    pass
```

2. **Backend** (`app/models/post.py`):
```python
class Platform(str, enum.Enum):
    NEW_PLATFORM = "new_platform"
```

3. **Frontend** - Update platform lists in components

### Customizing AI Prompts

Edit `app/services/generator.py`:
```python
PLATFORM_PROMPTS = {
    Platform.TWITTER: """
        Your custom prompt here...
    """
}
```

## 🐳 Docker Deployment

### Backend
```bash
cd backend
docker build -t campuscart-backend .
docker run -p 8000:8000 --env-file .env campuscart-backend
```

### Frontend
```bash
cd frontend
docker build -t campuscart-frontend .
docker run -p 3000:3000 -e NEXT_PUBLIC_API_URL=http://api:8000 campuscart-frontend
```

### Docker Compose
```bash
docker-compose up -d
```

## 📊 Database Schema

### Posts Table
- `id` - Primary key
- `content` - Post text
- `platform` - twitter/instagram/linkedin/facebook
- `status` - draft/approved/posted/rejected
- `scheduled_time` - When to post
- `engagement_data` - Metrics (likes, shares, etc.)

### Settings Table
- `key` - Setting identifier
- `value` - String value
- `value_json` - JSON for complex settings

## 🔮 Future Enhancements

- [ ] **Auto-image generation** with DALL·E
- [ ] **A/B testing** for post variations
- [ ] **Advanced analytics** with trends
- [ ] **Slack/Discord notifications** for approvals
- [ ] **Multi-brand support** for managing multiple accounts
- [ ] **Content calendar** with drag-and-drop scheduling
- [ ] **AI learning** from engagement data
- [ ] **Hashtag recommendations**
- [ ] **Competitor analysis**

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📄 License

MIT License - See LICENSE file for details

## 🆘 Support

- **Documentation**: See README files in backend/ and frontend/
- **Issues**: GitHub Issues
- **API Docs**: http://localhost:8000/docs

## 🙏 Acknowledgments

- OpenAI for GPT-4 API
- FastAPI framework
- Next.js team
- Social media platform APIs

---

Built with ❤️ for CampusCart
