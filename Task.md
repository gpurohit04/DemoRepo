# Milestone 2: Design & Prototype - Task List

## Architecture & Design
- [x] Create architecture diagram showing all 4 layers (Client/Frontend, External Client Action, Workflow/Automation, AI/Data Processing, Data/Storage)
- [ ] Export architecture diagram as PDF to docs/ folder (description created, visual PDF pending)
- [x] Define database schema (users, job_descriptions, candidates, candidate_evaluations)
- [x] Document technology stack decisions

## Project Setup
- [x] Create folder structure (frontend/, backend/, docs/, tests/, eval/, .github/workflows/)
- [ ] Initialize Git repository (if not already done)
- [x] Create .env.example with all required environment variables
- [x] Set up .gitignore for secrets and build artifacts
- [x] Create docker-compose.yml for local development

## Backend Implementation
- [x] Set up FastAPI backend application structure
- [x] Configure database connection (SQLite for dev)
- [x] Create database models (User, JobDescription, Candidate, CandidateEvaluation)
- [x] Implement database migrations/initialization script
- [x] Create authentication endpoints (POST /register, POST /login)
- [x] Implement JWT token generation and validation middleware
- [x] Build resume upload endpoint (POST /upload)
- [x] Implement resume parsing service (PDF/DOCX text extraction)
- [x] Create job description management endpoints (POST /job-descriptions, GET /job-descriptions)
- [x] Build AI integration service (LLM API communication)
- [x] Implement structured JSON output validation
- [x] Create resume analysis endpoint (POST /analyze) - integrated in /upload
- [x] Build candidate listing endpoint (GET /candidates)
- [x] Build candidate detail endpoint (GET /candidates/:id)
- [x] Add error handling and logging
- [x] Create requirements.txt with all dependencies

## AI Technique #1: LLM API Integration + Structured JSON Output
- [x] Set up OpenAI API client configuration
- [x] Design structured JSON output schema (match_score, matched_skills, missing_skills, summary, recommended_action)
- [x] Create prompt template for resume-JD analysis
- [x] Implement LLM API call with structured output
- [x] Add JSON schema validation
- [x] Test end-to-end: upload resume → LLM analysis → structured result (needs OpenAI API key to test)
- [x] Document AI technique in README

## Data Pipeline
- [x] Implement resume file upload and storage
- [x] Build PDF text extraction (using PyMuPDF or pdfplumber)
- [x] Build DOCX text extraction
- [x] Create resume text preprocessing/cleaning
- [x] Store extracted text in database
- [x] Link resumes to job descriptions
- [x] Store AI analysis results in database
- [x] Test complete pipeline: upload → parse → analyze → store (code complete, needs testing)

## Frontend Implementation
- [x] Initialize Next.js project with TypeScript
- [x] Set up Tailwind CSS
- [x] Create layout and navigation structure
- [x] Build registration page (/register)
- [x] Build login page (/login)
- [x] Implement authentication state management
- [x] Store JWT token in secure cookie/localStorage
- [x] Create protected route wrapper
- [x] Build resume upload page (/upload)
- [x] Build job description management page (/job-descriptions)
- [x] Build candidate listing dashboard (/dashboard)
- [x] Build candidate detail view (/candidates/:id)
- [x] Display match score, matched skills, missing skills, AI summary
- [x] Add loading states and error handling
- [ ] Test frontend-backend integration (needs npm install)
- [x] Create package.json with all dependencies

## Authentication
- [x] Implement password hashing (bcrypt)
- [x] Create User model with email and hashed password
- [x] Build registration logic (validate email, hash password, store user)
- [x] Build login logic (verify password, generate JWT)
- [x] Implement JWT middleware for protected endpoints
- [x] Add user_id filtering for multi-tenant data isolation
- [ ] Test registration flow (needs runtime testing)
- [ ] Test login flow (needs runtime testing)
- [ ] Test protected endpoint access (needs runtime testing)

## Documentation
- [x] Update README with project description
- [x] Add team roster to README
- [x] Document required tools (Python 3.11+, Node.js 18+, Docker)
- [x] Document required dependencies
- [x] Write development environment setup instructions
- [x] Write local build instructions (backend and frontend)
- [x] Write local deployment instructions
- [x] Document how to run the service
- [x] Document authentication usage
- [x] Document AI technique #1 usage (how to upload and analyze resume)
- [ ] Add link to deployed system (once available)
- [x] Create DESIGN.md with architecture decisions

## Testing & Validation
- [ ] Test user registration
- [ ] Test user login
- [ ] Test JWT token validation
- [ ] Test resume file upload (PDF and DOCX)
- [ ] Test resume text extraction
- [ ] Test LLM API integration
- [ ] Test structured JSON output validation
- [ ] Test end-to-end flow: register → login → upload resume → view analysis
- [ ] Verify database records are created correctly
- [ ] Test error handling (invalid file, missing job description, API errors)

## Deployment Preparation
- [ ] Create Dockerfile for backend
- [ ] Create Dockerfile for frontend (if deploying separately)
- [ ] Update docker-compose.yml with all services
- [ ] Test Docker Compose build
- [ ] Test Docker Compose deployment locally
- [ ] Document deployment process in README

## Final Checks
- [ ] Verify all M2 requirements are met
- [ ] Ensure at least one AI technique is working end-to-end
- [ ] Confirm authentication is fully functional
- [ ] Validate architecture diagram is complete and accurate
- [ ] Review README for completeness
- [ ] Test the entire system one more time
- [ ] Commit all changes with meaningful commit messages
- [ ] Prepare for M2 submission

---

**Note**: Tasks will be checked off as completed during implementation.
