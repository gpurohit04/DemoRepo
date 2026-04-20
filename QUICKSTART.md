# Quick Start Guide

## AI-Powered Resume Screening - Get Running in 5 Minutes

### Step 1: Install Dependencies

**Backend**:
```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**Frontend**:
```bash
cd frontend
npm install
```

### Step 2: Configure Environment

**Set OpenAI API Key**:
```bash
# Edit .env file in project root
nano .env

# Add your OpenAI API key:
OPENAI_API_KEY=sk-your-key-here
```

**Or export it**:
```bash
export OPENAI_API_KEY=sk-your-key-here
```

### Step 3: Initialize Database

```bash
cd backend
source venv/bin/activate
python init_db.py --with-sample-data
```

This creates:
- Database tables
- Sample recruiter account: `recruiter@example.com` / `password123`
- Sample job description

### Step 4: Start Backend

```bash
# From backend/ directory
uvicorn app.main:app --reload

# Should see:
# INFO:     Uvicorn running on http://127.0.0.1:8000
```

Keep this terminal open.

### Step 5: Start Frontend

Open a **new terminal**:

```bash
cd frontend
npm run dev

# Should see:
# Ready on http://localhost:3000
```

### Step 6: Access Application

Open browser to: **http://localhost:3000**

### Step 7: Test the System

**Option A: Use Sample Account**
1. Login with `recruiter@example.com` / `password123`
2. Click "Upload Resume"
3. Select "Senior Software Engineer" job
4. Enter any test email
5. Upload a PDF/DOCX resume
6. Wait 10-20 seconds for AI analysis
7. View results on dashboard

**Option B: Create New Account**
1. Click "Register"
2. Enter your email and password
3. Create a job description first
4. Then upload resumes

### Troubleshooting

**Backend won't start**:
```bash
# Check Python version
python3 --version  # Must be 3.11+

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

**Frontend won't start**:
```bash
# Check Node version
node --version  # Must be 18+

# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

**AI analysis fails**:
- Verify OpenAI API key is set in `.env`
- Check API key has available credits
- Review backend logs for error details

**Upload fails**:
- Ensure file is PDF or DOCX
- Check file size is under 10MB
- Make sure a job description exists

### API Documentation

Access auto-generated API docs at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Using Docker (Optional)

```bash
# From project root
docker-compose up --build

# Access at:
# - Frontend: http://localhost:3000
# - Backend: http://localhost:8000
```

### Sample Resume for Testing

If you don't have a resume, create a simple text file:

**sample_resume.txt** (save as PDF):
```
John Doe
john.doe@email.com
+1 (555) 123-4567

Senior Software Engineer

EXPERIENCE
- 6 years Python development
- 4 years React frontend
- SQL database design
- REST API development
- Git version control

SKILLS
Python, React, JavaScript, SQL, Git, REST APIs, 
Docker, FastAPI, PostgreSQL

EDUCATION
BS Computer Science, University XYZ, 2018
```

### Next Steps

1. **Explore Dashboard**: View candidates, filter by job, check match scores
2. **Review AI Analysis**: Click candidate to see detailed evaluation
3. **Manage Jobs**: Add new job descriptions
4. **Upload More Resumes**: Test with different candidate profiles
5. **Read Documentation**: See [README.md](README.md) for full details

### Getting Help

- **Documentation**: See [README.md](README.md)
- **Architecture**: See [docs/DESIGN.md](docs/DESIGN.md)
- **Implementation Details**: See [IMPLEMENTATION_SUMMARY.md](IMPLEMENTATION_SUMMARY.md)
- **Task Tracking**: See [Task.md](Task.md)

---

**Having Issues?** Check backend terminal logs for detailed error messages.

**Ready for Production?** See README.md for deployment instructions.
