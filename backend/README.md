# CampusCart Social Agent - Backend

Autonomous social media content management system for CampusCart.

## Features

- 🤖 AI-powered content generation using OpenAI GPT-4
- 📅 Automated post scheduling
- 🔄 Multi-platform support (Twitter/X, Instagram, LinkedIn, Facebook)
- ✅ Human-in-the-loop approval workflow
- 📊 Analytics and engagement tracking
- ⚙️ Configurable settings and templates

## Tech Stack

- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM with async support
- **Azure Cosmos DB (PostgreSQL)** - Database
- **OpenAI API** - Content generation
- **APScheduler** - Job scheduling
- **Tweepy** - Twitter/X API
- **Facebook Graph API** - Facebook & Instagram
- **LinkedIn API** - LinkedIn posting

## Setup

### Prerequisites

- Python 3.10+
- Azure Cosmos DB for PostgreSQL instance
- API keys for:
  - OpenAI
  - Twitter/X
  - Facebook/Instagram
  - LinkedIn

### Installation

1. Clone the repository and navigate to backend:
```bash
cd backend
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your actual credentials
```

5. Initialize database:
```bash
# Create tables
python -m app.init_db
```

### Running the Server

Development mode:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Production mode:
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
backend/
├── app/
│   ├── api/
│   │   └── routes/          # API endpoints
│   │       ├── posts.py     # Post management
│   │       ├── settings.py  # App settings
│   │       └── analytics.py # Analytics
│   ├── core/
│   │   ├── config.py        # Configuration
│   │   └── database.py      # Database setup
│   ├── models/              # Database models
│   │   ├── post.py
│   │   └── settings.py
│   ├── schemas/             # Pydantic schemas
│   │   ├── post.py
│   │   └── settings.py
│   ├── services/            # Business logic
│   │   ├── generator.py    # AI content generation
│   │   ├── scheduler.py    # Post scheduling
│   │   └── poster.py       # Platform posting
│   └── main.py             # FastAPI app
├── requirements.txt
└── .env.example
```

## Key Endpoints

### Posts
- `GET /api/posts` - List all posts
- `POST /api/posts` - Create post manually
- `POST /api/posts/generate` - Generate AI posts
- `PATCH /api/posts/{id}` - Update post
- `PATCH /api/posts/{id}/status` - Approve/reject
- `DELETE /api/posts/{id}` - Delete post

### Analytics
- `GET /api/analytics/engagement` - Engagement stats
- `GET /api/analytics/performance` - Performance metrics
- `GET /api/analytics/success-rate` - Success rates

### Settings
- `GET /api/settings` - List settings
- `POST /api/settings` - Create setting
- `PATCH /api/settings/{key}` - Update setting

## Database Schema

### Posts Table
- `id` - Primary key
- `content` - Post text
- `image_url` - Optional image
- `platform` - twitter/instagram/linkedin/facebook
- `status` - draft/approved/posted/rejected
- `scheduled_time` - When to post
- `posted_time` - When posted
- `engagement_data` - JSON with metrics
- `prompt_used` - AI prompt
- `generation_model` - AI model used

### Settings Table
- `id` - Primary key
- `key` - Setting identifier
- `value` - String value
- `value_json` - JSON value
- `description` - Setting description
- `is_active` - Active flag

## Configuration

Key settings in `.env`:

```env
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db
OPENAI_API_KEY=sk-...
TWITTER_BEARER_TOKEN=...
FACEBOOK_ACCESS_TOKEN=...
INSTAGRAM_ACCESS_TOKEN=...
LINKEDIN_ACCESS_TOKEN=...
```

## Development

### Adding New Platforms

1. Add platform to `Platform` enum in `models/post.py`
2. Create posting method in `services/poster.py`
3. Add prompt template in `services/generator.py`

### Customizing Content Generation

Edit prompt templates in `services/generator.py`:
```python
PLATFORM_PROMPTS = {
    Platform.TWITTER: "Your custom prompt...",
    ...
}
```

## License

MIT
