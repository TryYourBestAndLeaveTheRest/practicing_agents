# CampusCart Social Agent - Quick Reference

## 🚀 Starting the Application

### Development Mode

**Backend:**
```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn app.main:app --reload
```
Access at: http://localhost:8000

**Frontend:**
```bash
cd frontend
npm run dev
```
Access at: http://localhost:3000

### Production Mode

**Docker Compose:**
```bash
docker-compose up -d
```

**Individual Services:**
```bash
# Backend
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4

# Frontend
cd frontend
npm run build
npm start
```

## 📦 Installation Commands

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m app.init_db
```

**Frontend:**
```bash
cd frontend
npm install
```

## 🗄️ Database Commands

**Initialize Database:**
```bash
cd backend
source venv/bin/activate
python -m app.init_db
```

**Connect to Database:**
```bash
# PostgreSQL
psql -U username -d database_name

# Azure Cosmos DB
psql "postgresql://user:pass@host:5432/db?sslmode=require"
```

**Common SQL Queries:**
```sql
-- View all posts
SELECT id, platform, status, content FROM posts ORDER BY created_at DESC LIMIT 10;

-- Count by status
SELECT status, COUNT(*) FROM posts GROUP BY status;

-- Recent approved posts
SELECT * FROM posts WHERE status = 'approved' ORDER BY scheduled_time;

-- Clear all draft posts
DELETE FROM posts WHERE status = 'draft';

-- View settings
SELECT * FROM settings;
```

## 🔧 Common Operations

### Generate Posts via API

```bash
curl -X POST http://localhost:8000/api/posts/generate \
  -H "Content-Type: application/json" \
  -d '{
    "platforms": ["twitter"],
    "num_variations": 3,
    "topic": "Student productivity tips"
  }'
```

### Approve a Post

```bash
curl -X PATCH http://localhost:8000/api/posts/1/status \
  -H "Content-Type: application/json" \
  -d '{"status": "approved"}'
```

### Get All Drafts

```bash
curl http://localhost:8000/api/posts?status=draft
```

### View API Documentation

Visit: http://localhost:8000/docs

## 🐛 Troubleshooting

### Backend Not Starting

```bash
# Check Python version (need 3.10+)
python --version

# Reinstall dependencies
pip install --force-reinstall -r requirements.txt

# Check if port 8000 is in use
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# View logs
tail -f logs/app.log
```

### Frontend Not Starting

```bash
# Clear cache
rm -rf .next node_modules
npm install

# Check Node version (need 18+)
node --version

# Check if port 3000 is in use
lsof -i :3000  # Linux/Mac
netstat -ano | findstr :3000  # Windows
```

### Database Connection Issues

```bash
# Test database connection
psql "your_database_url_here"

# Check if PostgreSQL is running
systemctl status postgresql  # Linux
brew services list  # Mac

# View SQLAlchemy logs (set echo=True in database.py)
```

### OpenAI API Issues

```bash
# Test API key
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer YOUR_API_KEY"

# Check usage/billing
# Visit: https://platform.openai.com/usage
```

## 📝 Configuration Files

### Backend .env
```env
DATABASE_URL=postgresql+asyncpg://user:pass@host:5432/db
OPENAI_API_KEY=sk-...
TWITTER_BEARER_TOKEN=...
SECRET_KEY=your-secret-key
CORS_ORIGINS=http://localhost:3000
```

### Frontend .env.local
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## 🔐 Getting API Keys

**OpenAI:** https://platform.openai.com/api-keys
**Twitter:** https://developer.twitter.com/en/portal/dashboard
**Facebook/Instagram:** https://developers.facebook.com/apps/
**LinkedIn:** https://www.linkedin.com/developers/apps/

## 📊 Monitoring

### Check Application Health

```bash
# Backend health
curl http://localhost:8000/health

# Frontend (should return HTML)
curl http://localhost:3000
```

### View Logs

**Backend:**
```bash
# If using uvicorn directly
# Logs appear in terminal

# If using systemd
journalctl -u campuscart-backend -f

# If using Docker
docker logs -f campuscart-backend
```

**Frontend:**
```bash
# Development logs appear in terminal

# Production logs
pm2 logs campuscart-frontend  # if using PM2
docker logs -f campuscart-frontend  # if using Docker
```

## 🧪 Testing

### Test AI Generation

1. Visit http://localhost:3000/drafts
2. Click "Generate Posts"
3. Select platforms and topic
4. Check generated content

### Test Post Approval

1. Go to Drafts page
2. Click "Approve" on a post
3. Go to Scheduler page
4. Verify post appears in calendar

### Test API Endpoints

```bash
# Get all posts
curl http://localhost:8000/api/posts

# Get statistics
curl http://localhost:8000/api/posts/stats/overview

# Get engagement data
curl http://localhost:8000/api/analytics/engagement
```

## 🔄 Updates and Maintenance

### Update Backend Dependencies

```bash
cd backend
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

### Update Frontend Dependencies

```bash
cd frontend
npm update
```

### Database Migration (when schema changes)

```bash
cd backend
source venv/bin/activate
# Option 1: Recreate tables (DATA LOSS!)
python -m app.init_db

# Option 2: Use Alembic (recommended for production)
alembic revision --autogenerate -m "description"
alembic upgrade head
```

## 🎨 Customization

### Change AI Prompts

Edit: `backend/app/services/generator.py`
```python
PLATFORM_PROMPTS = {
    Platform.TWITTER: "Your custom prompt..."
}
```

### Change Frontend Colors

Edit: `frontend/tailwind.config.js`
```javascript
theme: {
  extend: {
    colors: {
      primary: { ... }
    }
  }
}
```

### Add New Platform

1. Add to enum: `backend/app/models/post.py`
2. Add poster method: `backend/app/services/poster.py`
3. Add prompt: `backend/app/services/generator.py`
4. Update frontend platform lists

## 🚨 Emergency Stops

**Stop All Services:**
```bash
# If using Docker Compose
docker-compose down

# If running manually
# Press Ctrl+C in each terminal

# Find and kill processes
pkill -f "uvicorn app.main"
pkill -f "next dev"
```

## 📱 Social Media Platform Limits

| Platform | Character Limit | Images | Notes |
|----------|----------------|--------|-------|
| Twitter  | 280 chars      | Yes    | 4 images max |
| LinkedIn | No limit       | Yes    | 1300 chars recommended |
| Instagram| 2200 chars     | Required | Carousel supported |
| Facebook | 63,206 chars   | Yes    | 500 chars recommended |

## 🎯 Quick Tips

1. **Start Simple**: Begin with Twitter only, it's the easiest to test
2. **Test Mode**: Use a test account before production
3. **Monitor Costs**: Check OpenAI usage regularly
4. **Backup Database**: Regular backups of production data
5. **Version Control**: Commit .env.example, not .env
6. **Rate Limits**: Respect platform API rate limits
7. **Error Handling**: Check logs for failed posts
8. **Content Review**: Always review AI content before posting

## 📞 Support Resources

- API Docs: http://localhost:8000/docs
- Main README: /README.md
- Setup Guide: /SETUP.md
- Structure: /STRUCTURE.md
- Backend README: /backend/README.md
- Frontend README: /frontend/README.md
