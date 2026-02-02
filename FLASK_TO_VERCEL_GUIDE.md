# SmartEDU - Convert from Flask to Vercel

## Changes Made

### 1. Project Structure
```
smartedu/
├── api/
│   └── index.py          # Vercel serverless handler
├── backend/              # Business logic (unchanged)
├── frontend/             # Static HTML/CSS/JS (unchanged)
├── vercel.json          # Vercel configuration
├── requirements.txt     # Python dependencies
└── VERCEL_DEPLOYMENT.md # Deployment guide
```

### 2. Flask to Vercel Conversion

**Before (Flask):**
```bash
python run.py  # Runs on localhost:5000
```

**After (Vercel):**
- No Flask server needed
- Uses serverless functions
- Deploys to Vercel's infrastructure
- Auto-scales based on demand

### 3. API Endpoints (Same as before)
All API endpoints work exactly the same:
- `GET /api/lessons`
- `GET /api/books?age=14`
- `POST /api/auth/signup`
- `POST /api/chatbot`
- `POST /api/generate-worksheet`
- etc.

### 4. How Vercel Works

**Local Development:**
```bash
python run.py  # Still works locally
```

**Deployment:**
1. Push to GitHub
2. Vercel detects changes
3. Builds with: `pip install -r requirements.txt`
4. Deploys api/index.py as serverless handler
5. Serves frontend/ as static files

### 5. Environment Variables

Set these in Vercel Dashboard:
```
GROQ_API_KEY=your_key
SECRET_KEY=your_secret
FLASK_ENV=production
```

### 6. Database Considerations

**Current (SQLite):**
- Works on Vercel's temporary filesystem
- Data resets after function timeout
- Good for development/testing

**For Production:**
Use a cloud database like:
- PostgreSQL (Heroku, Render, Neon)
- MongoDB (Atlas)
- MySQL (PlanetScale)

Update `backend/config.py`:
```python
SQLALCHEMY_DATABASE_URI = os.getenv("DATABASE_URL")
```

### 7. Deployment Steps

1. **Prerequisites:**
   ```bash
   # Install Vercel CLI (optional)
   npm install -g vercel
   ```

2. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Prepare for Vercel deployment"
   git push
   ```

3. **Deploy via Vercel Dashboard:**
   - Go to https://vercel.com
   - Click "New Project"
   - Select your GitHub repository
   - Click "Deploy"
   - Vercel auto-configures everything!

4. **Or Deploy via CLI:**
   ```bash
   vercel
   ```

5. **Set Environment Variables:**
   - Go to Project Settings
   - Add environment variables
   - Redeploy

### 8. Testing After Deployment

Once deployed, test these:
```bash
# Get lessons
curl https://your-vercel-url.vercel.app/api/lessons

# Get books
curl https://your-vercel-url.vercel.app/api/books?age=14

# User signup
curl -X POST https://your-vercel-url.vercel.app/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"123456"}'
```

### 9. Files Modified/Created

**Created:**
- `api/index.py` - Vercel serverless handler
- `vercel.json` - Vercel configuration
- `requirements.txt` - Root-level dependencies
- `VERCEL_DEPLOYMENT.md` - Deployment guide
- `package.json` - Project metadata

**Unchanged:**
- `backend/` - All backend code
- `frontend/` - All frontend code
- `run.py` - Still works for local development

### 10. Costs

**Vercel Pricing:**
- Free: 100 serverless function invocations/day
- Hobby: $20/month unlimited
- Pro: $20/month per seat

Perfect for educational platforms!

## Quick Start

```bash
# 1. Install dependencies (local only)
pip install -r requirements.txt

# 2. Test locally
python run.py
# Visit http://localhost:5000

# 3. Push to GitHub
git add .
git commit -m "Ready for Vercel"
git push origin main

# 4. Deploy
# Visit vercel.com, import repository, deploy!

# 5. Your app is live at:
# https://smartedu-xxxx.vercel.app
```

## Differences from Flask

| Aspect | Flask | Vercel |
|--------|-------|--------|
| **Server Type** | Traditional | Serverless |
| **Startup** | Fast | Very fast |
| **Scaling** | Manual | Automatic |
| **Cost** | Server per month | Per invocation |
| **Deployment** | Manual SSH | Auto from Git |
| **Database** | SQLite (local) | Cloud needed |
| **Dev Experience** | Standard | Same |

## Support Resources

- Vercel Docs: https://vercel.com/docs
- Flask Docs: https://flask.palletsprojects.com
- Python on Vercel: https://vercel.com/docs/concepts/functions/serverless-functions/runtimes/python

## Rollback

If you need to go back to Flask:
```bash
python run.py  # Still works!
```

The `run.py` file hasn't changed and still works for local development.
