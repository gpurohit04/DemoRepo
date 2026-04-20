# Architecture Diagram Description

## AI-Powered Resume Screening & Recruiter Dashboard

### System Architecture Overview

This document describes the system architecture diagram. A visual PDF diagram should be created using tools like draw.io, Lucidchart, or Excalidraw and saved as `Architecture_Diagram.pdf` in this directory.

---

## Layer 1: Client & Frontend Layer

**Components**:
1. **Recruiter's PC**
   - Web browser accessing the application
   - Secure HTTPS connection

2. **Recruiter Dashboard UI (React/Next.js)**
   - Login/Registration pages
   - Candidate listing with filters
   - Candidate detail views
   - Job description management
   - Resume upload interface

3. **Secured Login (Authentication)**
   - JWT token-based authentication
   - Secure credential storage
   - Protected route middleware

**Data Flow**:
- User authenticates and receives JWT token
- Token included in all subsequent API requests
- Frontend reads candidate data and displays in dashboard

---

## Layer 2: External Client Action

**Component**: **Candidate Application via Email**

**Current State (M2)**:
- Direct upload through web interface
- File selected from local file system

**Future State (M3)**:
- Candidate sends resume as email attachment to designated address (e.g., resumes@company.com)
- Email acts as trigger for automated workflow

**Indicated on Diagram**:
- Email icon with "Candidate Application via Email"
- Arrow pointing to Workflow Layer

---

## Layer 3: Workflow & Automation Layer

**Technology**: n8n Orchestration Engine + FastAPI Backend

### Sub-Components:

1. **Email Trigger (Monitor Inbox)**
   - IMAP connection to recruitment email
   - Detects incoming candidate emails
   - Extracts metadata (sender email, timestamp)

2. **Attachment Handler (Download Resume)**
   - Downloads PDF/DOCX file from email
   - Validates file type and size
   - Saves to temporary storage

3. **Workflow Logic (Coordinator)**
   - Orchestrates processing sequence
   - Routes data between components
   - Handles errors and retries

4. **AI API Communication**
   - Sends resume text + job description to AI layer
   - Receives structured JSON response
   - Validates response format

5. **JSON Result Transformation**
   - Parses AI response
   - Validates against schema
   - Transforms to database format

6. **Database Update Actions**
   - Creates candidate record
   - Stores evaluation results
   - Updates application status

**Data Flow**:
- (1) Email arrives → (2) Resume downloaded → (3) Text extracted →
- (4) Sent to AI layer → (5) Response parsed → (6) Data stored

---

## Layer 4: AI & Data Processing Layer

**Component**: **Large Language Model (LLM) / AI API**

### AI Processing Steps:

1. **Resume Parsing (NLU)**
   - Natural language understanding
   - Text extraction and cleaning
   - Structure identification

2. **Job Description Analysis**
   - Extract required/preferred skills
   - Identify experience requirements
   - Understand role expectations

3. **Resume-to-JD Semantic Matching**
   - Compare candidate qualifications to job requirements
   - Identify skill overlaps
   - Assess experience alignment

4. **Skill Gap Identification**
   - Determine missing required skills
   - Highlight areas for candidate development
   - Assess training needs

5. **Score Calculation**
   - Calculate overall match percentage (0-100)
   - Weight different factors
   - Generate confidence score

6. **Recruiter Notes Generation**
   - Write human-readable summary
   - Provide hiring recommendation
   - Suggest interview questions

### Optional Component (Future):
**Embeddings/Vector Search**
- Sentence-transformers for text embeddings
- ChromaDB for vector storage
- Semantic similarity search for multi-job ranking

**Model Options**:
- Cloud: OpenAI GPT-4 (via API)
- Local: Llama 3/Mistral via Ollama

**Data Flow**:
- Receives: Resume text + Job description
- Processes: Through 6-step pipeline
- Returns: Structured JSON evaluation

---

## Layer 5: Data & Storage Layer

### Components:

1. **Relational Database (PostgreSQL/Supabase)**
   
   **Tables**:
   - `users` - Recruiter accounts
   - `job_descriptions` - Active job postings
   - `candidates` - Applicant profiles
   - `candidate_evaluations` - AI analysis results
   - `platform_status` - System health and audit logs

   **Relationships**:
   - User → Job Descriptions (1:N)
   - Job Description → Candidates (1:N)
   - Candidate → Evaluation (1:1)

2. **Cloud Object Storage (Resume Files)**
   - PDF files (original resumes)
   - DOCX files (original resumes)
   - Organized by timestamp and candidate ID
   - Metadata: filename, size, upload date

**Data Flow**:
- Write: Workflow layer creates/updates records
- Read: Frontend queries via backend API
- Storage: Original files preserved for audit

---

## End-to-End Data Flow Diagram

### Resume Submission to Dashboard Display:

```
1. Candidate → Email with Resume → Recruitment Inbox
2. n8n Email Trigger → Detects new email
3. Attachment Handler → Downloads resume.pdf
4. File Storage → Saves to cloud/local storage
5. Resume Parser → Extracts text from PDF
6. Database → Retrieves matching job description
7. AI Service → Receives resume text + JD
8. LLM → Analyzes and generates evaluation
9. JSON Transformer → Validates response
10. Database → Stores candidate + evaluation
11. Frontend → Queries API for candidates
12. Dashboard → Displays candidate with match score
13. Recruiter → Clicks for detailed view
14. Detail Page → Shows full AI analysis
```

---

## Communication Protocols

### Frontend ↔ Backend
- Protocol: HTTPS/REST
- Format: JSON
- Authentication: JWT Bearer tokens
- Error Handling: HTTP status codes

### Backend ↔ AI Layer
- Cloud Model: HTTPS/REST to OpenAI API
- Local Model: HTTP to Ollama endpoint
- Format: JSON (request and response)
- Timeout: 60 seconds

### Backend ↔ Database
- Protocol: PostgreSQL wire protocol
- Connection: Pooled connections via SQLAlchemy
- Transactions: ACID compliant

### n8n ↔ Email Server
- Protocol: IMAP/SMTP
- Authentication: Email credentials
- Polling: Every 30 seconds (configurable)

---

## Security Boundaries

1. **Frontend → Backend**: JWT authentication, CORS validation
2. **Backend → Database**: Parameterized queries, SQL injection prevention
3. **Backend → AI API**: API key authentication, rate limiting
4. **Email → Workflow**: Sender validation, attachment scanning

---

## Deployment Architecture

### Development:
```
┌─────────────────────────────────────────┐
│  Developer Machine                      │
│  ┌──────────────┐  ┌─────────────────┐│
│  │ Frontend:3000│  │  Backend:8000   ││
│  │  (Next.js)   │←→│   (FastAPI)     ││
│  └──────────────┘  └─────────────────┘│
│         ↓                    ↓         │
│  ┌────────────────────────────────────┐│
│  │  SQLite (resume_screening.db)     ││
│  └────────────────────────────────────┘│
└─────────────────────────────────────────┘
```

### Production (Docker Compose):
```
┌───────────────────────────────────────────────┐
│  Docker Host                                  │
│  ┌──────────────────────────────────────────┐│
│  │ Container: frontend (Next.js)      :3000 ││
│  └──────────────────────────────────────────┘│
│                    ↓                          │
│  ┌──────────────────────────────────────────┐│
│  │ Container: backend (FastAPI)       :8000 ││
│  └──────────────────────────────────────────┘│
│                    ↓                          │
│  ┌──────────────────────────────────────────┐│
│  │ Container: db (PostgreSQL)         :5432 ││
│  └──────────────────────────────────────────┘│
│  ┌──────────────────────────────────────────┐│
│  │ Volumes: postgres_data, uploads_data     ││
│  └──────────────────────────────────────────┘│
└───────────────────────────────────────────────┘
```

---

## Diagram Visual Elements

### Suggested Visual Representation:

**Colors**:
- Client Layer: Light Blue (#E3F2FD)
- Workflow Layer: Light Green (#E8F5E9)
- AI Layer: Light Purple (#F3E5F5)
- Data Layer: Light Orange (#FFF3E0)

**Icons**:
- Computer/Browser for Client
- Email envelope for External Action
- Gear/Cog for Workflow Automation
- Brain/CPU for AI Processing
- Database cylinder for Storage
- Document for Files

**Arrows**:
- Solid arrows for data flow
- Dashed arrows for optional/future features
- Bidirectional arrows for request/response

**Labels**:
- Clear component names
- Data format indicators (JSON, PDF, etc.)
- Protocol names (HTTPS, IMAP)
- Port numbers where relevant

---

## Creating the Actual PDF Diagram

**Recommended Tools**:
1. **Draw.io** (diagrams.net) - Free, web-based
2. **Lucidchart** - Professional diagramming tool
3. **Excalidraw** - Hand-drawn style diagrams
4. **Microsoft Visio** - Enterprise diagramming
5. **Mermaid** - Code-based diagrams

**Steps**:
1. Open tool of choice
2. Create 5 swim lanes (one per layer)
3. Add components as boxes/rectangles
4. Connect with arrows showing data flow
5. Add labels for all arrows and components
6. Export as PDF: `Architecture_Diagram.pdf`
7. Place in `docs/` directory
8. Reference in README and proposal

---

**Last Updated**: April 20, 2026  
**Milestone**: M2 - Design & Prototype
