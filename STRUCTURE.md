# CampusCart Social Agent - Project Structure

```
my-agent/
├── README.md                      # Main project documentation
├── SETUP.md                       # Detailed setup instructions
├── docker-compose.yml             # Docker orchestration
├── start.sh                       # Quick start script
├── .gitignore                     # Git ignore rules
│
├── backend/                       # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py               # FastAPI application entry
│   │   ├── init_db.py            # Database initialization script
│   │   │
│   │   ├── core/                 # Core configuration
│   │   │   ├── config.py         # App settings
│   │   │   └── database.py       # Database connection
│   │   │
│   │   ├── models/               # Database models
│   │   │   ├── post.py           # Post model & enums
│   │   │   └── settings.py       # Settings model
│   │   │
│   │   ├── schemas/              # Pydantic schemas
│   │   │   ├── post.py           # Post request/response schemas
│   │   │   └── settings.py       # Settings schemas
│   │   │
│   │   ├── services/             # Business logic
│   │   │   ├── generator.py     # AI content generation
│   │   │   ├── scheduler.py     # Job scheduling
│   │   │   └── poster.py        # Social media posting
│   │   │
│   │   └── api/
│   │       └── routes/           # API endpoints
│   │           ├── posts.py      # Post management endpoints
│   │           ├── settings.py   # Settings endpoints
│   │           └── analytics.py  # Analytics endpoints
│   │
│   ├── requirements.txt          # Python dependencies
│   ├── .env.example              # Environment template
│   ├── .gitignore
│   ├── Dockerfile
│   └── README.md
│
└── frontend/                      # Next.js Frontend
    ├── app/
    │   ├── layout.tsx            # Root layout with sidebar
    │   ├── page.tsx              # Overview/Dashboard page
    │   ├── globals.css           # Global styles
    │   │
    │   ├── drafts/
    │   │   └── page.tsx          # Drafts management page
    │   │
    │   ├── scheduler/
    │   │   └── page.tsx          # Calendar & scheduler page
    │   │
    │   └── settings/
    │       └── page.tsx          # Settings page
    │
    ├── components/               # React components
    │   ├── Sidebar.tsx           # Navigation sidebar
    │   ├── PostCard.tsx          # Post display card
    │   └── GenerateModal.tsx     # AI generation modal
    │
    ├── lib/
    │   └── api.ts                # API client & types
    │
    ├── package.json              # Node dependencies
    ├── tsconfig.json             # TypeScript config
    ├── tailwind.config.js        # Tailwind CSS config
    ├── postcss.config.js         # PostCSS config
    ├── next.config.js            # Next.js config
    ├── .env.local.example        # Environment template
    ├── .gitignore
    ├── Dockerfile
    └── README.md
```

## Component Descriptions

### Backend Components

**Core (`app/core/`)**
- `config.py` - Loads environment variables and application settings
- `database.py` - Sets up async SQLAlchemy engine and session management

**Models (`app/models/`)**
- `post.py` - Post table schema with status and platform enums
- `settings.py` - Application settings table

**Schemas (`app/schemas/`)**
- Pydantic models for request validation and response serialization
- Type-safe data transfer between API and services

**Services (`app/services/`)**
- `generator.py` - OpenAI integration for content creation
  - Platform-specific prompts
  - Multiple variation generation
  - Default topic suggestions
  
- `scheduler.py` - APScheduler background jobs
  - Checks for scheduled posts every 5 minutes
  - Automatically publishes approved posts
  
- `poster.py` - Social media API integrations
  - Twitter/X API v2 (tweepy)
  - Facebook Graph API
  - Instagram Graph API
  - LinkedIn API

**API Routes (`app/api/routes/`)**
- `posts.py` - CRUD operations for posts, generation, approval
- `analytics.py` - Engagement stats, performance metrics
- `settings.py` - Configuration management

### Frontend Components

**Pages (`app/`)**
- `page.tsx` - Dashboard with stats cards and recent posts
- `drafts/page.tsx` - Post review and approval interface
- `scheduler/page.tsx` - Calendar view and schedule management
- `settings/page.tsx` - Platform configuration and API keys

**Components (`components/`)**
- `Sidebar.tsx` - Persistent navigation sidebar
- `PostCard.tsx` - Displays individual post with approve/reject actions
- `GenerateModal.tsx` - AI post generation dialog

**Library (`lib/`)**
- `api.ts` - Axios-based API client with TypeScript types

## Data Flow

```
User Action (Frontend)
    ↓
API Call (axios)
    ↓
FastAPI Route Handler
    ↓
Business Logic (Services)
    ↓
Database (via SQLAlchemy)
    ↓
Response → Frontend → UI Update
```

## Key Technologies

### Backend
- **FastAPI** - Modern async Python web framework
- **SQLAlchemy** - ORM with async support
- **Pydantic** - Data validation
- **APScheduler** - Background job scheduling
- **OpenAI** - GPT-4 for content generation
- **Tweepy** - Twitter API client
- **httpx** - Async HTTP client

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Utility-first styling
- **Axios** - HTTP client
- **Lucide React** - Icon library
- **react-calendar** - Calendar component
- **date-fns** - Date utilities

## Environment Variables

### Backend Required
- `DATABASE_URL` - PostgreSQL connection string
- `OPENAI_API_KEY` - OpenAI API key
- `SECRET_KEY` - JWT signing key
- Platform-specific API keys (Twitter, Facebook, etc.)

### Frontend Required
- `NEXT_PUBLIC_API_URL` - Backend API base URL

## Database Schema

### posts
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| content | TEXT | Post text |
| image_url | VARCHAR(500) | Optional image |
| platform | ENUM | twitter/instagram/linkedin/facebook |
| status | ENUM | draft/approved/posted/rejected |
| scheduled_time | TIMESTAMP | When to post |
| posted_time | TIMESTAMP | When posted |
| created_at | TIMESTAMP | Creation time |
| engagement_data | JSON | Likes, shares, etc. |

### settings
| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| key | VARCHAR(100) | Setting identifier |
| value | TEXT | String value |
| value_json | JSON | Complex values |
| is_active | BOOLEAN | Active flag |

## API Endpoints

### Posts
- `GET /api/posts` - List posts (with filters)
- `POST /api/posts` - Create post manually
- `POST /api/posts/generate` - Generate AI posts
- `PATCH /api/posts/{id}` - Update post
- `PATCH /api/posts/{id}/status` - Change status
- `DELETE /api/posts/{id}` - Delete post
- `GET /api/posts/stats/overview` - Get statistics

### Analytics
- `GET /api/analytics/engagement` - Engagement metrics
- `GET /api/analytics/performance` - Performance over time
- `GET /api/analytics/success-rate` - Success rates

### Settings
- `GET /api/settings` - List all settings
- `GET /api/settings/{key}` - Get specific setting
- `POST /api/settings` - Create setting
- `PATCH /api/settings/{key}` - Update setting
- `DELETE /api/settings/{key}` - Delete setting
