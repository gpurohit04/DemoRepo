# Design Document

## AI-Powered Resume Screening and Recruiter Dashboard

### System Architecture Overview

The system follows a layered architecture pattern with clear separation of concerns:

#### 1. Client & Frontend Layer
- **Technology**: Next.js 14 with TypeScript and Tailwind CSS
- **Responsibility**: User interface for recruiters
- **Components**:
  - Authentication (login/registration pages)
  - Dashboard (candidate listing with filtering)
  - Candidate detail view (full AI analysis)
  - Job description management
  - Resume upload interface
- **State Management**: React hooks with local storage for JWT tokens
- **API Communication**: Axios client with JWT interceptors

#### 2. External Client Action Layer
- **Current State (M2)**: Direct file upload via web interface
- **Future State (M3)**: Email-based resume submission
  - Candidates send resumes to dedicated email address
  - n8n workflow monitors inbox via IMAP
  - Automated trigger initiates processing pipeline
- **Rationale**: Email submission provides familiar UX for candidates and reduces friction in application process

#### 3. Workflow & Automation Layer
- **Technology**: FastAPI (Python)
- **Responsibility**: Orchestrate data flow between components
- **Components**:
  - File upload handling
  - Resume text extraction routing
  - AI API communication
  - Database operations
  - JSON response validation
- **Design Pattern**: Service layer pattern with clear separation between routers (controllers) and services (business logic)

#### 4. AI & Data Processing Layer
- **Primary AI Backend**: OpenAI GPT-4 API
- **Secondary Option**: Local model via Ollama (for privacy/cost considerations)
- **Processing Pipeline**:
  1. Resume text extraction (PyMuPDF for PDF, python-docx for DOCX)
  2. Text preprocessing and cleaning
  3. Job description retrieval from database
  4. Prompt construction with structured output schema
  5. LLM analysis with JSON mode
  6. Response validation and parsing
  7. Evaluation storage

#### 5. Data & Storage Layer
- **Database**: SQLite (development) / PostgreSQL (production)
- **Schema Design**:
  - `users` - Authentication and user management
  - `job_descriptions` - Job postings with requirements
  - `candidates` - Candidate profile and resume metadata
  - `candidate_evaluations` - AI analysis results
- **File Storage**: Local filesystem for resume files
  - Organized by timestamp and candidate email
  - Future: Cloud object storage (S3/GCS) for production
- **Multi-tenancy**: All data filtered by user_id for isolation

### AI Technique Implementation Details

#### LLM API Integration
**Purpose**: Primary AI backend for intelligent resume analysis

**Implementation**:
- OpenAI GPT-4 API via official Python SDK
- Structured prompts with system and user messages
- JSON mode for consistent output format
- Temperature set to 0.3 for deterministic results
- Token limit of 1500 for analysis responses

**Rationale**:
- GPT-4 provides strong natural language understanding
- Reliable structured output generation
- Good at skill extraction and semantic matching
- Widely used with extensive documentation

**Evaluation Approach**:
- F1 score on skill extraction against manually annotated ground truth
- Correlation of match scores with human recruiter assessments (target: Spearman rho > 0.7)
- Response latency measurement (target: < 10 seconds)
- Schema compliance rate (target: > 99%)

#### Structured JSON Output Generation
**Purpose**: Ensure all AI outputs are machine-readable and database-compatible

**Implementation**:
- Predefined Pydantic schema (EvaluationResult)
- Fields: match_score (float 0-100), matched_skills (list), missing_skills (list), summary (string), recommended_action (string)
- JSON parsing with error handling
- Validation before database insertion

**Rationale**:
- Eliminates manual parsing of free-form text
- Enables reliable dashboard display
- Facilitates future analytics and reporting
- Reduces downstream error handling complexity

**Evaluation Approach**:
- Schema compliance percentage across all processed resumes
- Error rate tracking for malformed responses
- Retry/fallback mechanism success rate

### Data Flow

**Resume Upload → Analysis → Display**:

1. User uploads resume file via frontend
2. Frontend sends multipart form data to `/candidates/upload`
3. Backend validates file type and size
4. Resume saved to file system
5. Text extraction service processes PDF/DOCX
6. Service retrieves matching job description from database
7. AI service constructs analysis prompt
8. LLM API call with structured output request
9. Response parsed and validated
10. Candidate and evaluation records created in database
11. Frontend receives complete analysis
12. Dashboard displays candidate with match score
13. Detailed view shows full AI analysis

### Security Considerations

#### Authentication
- JWT-based token authentication
- Bcrypt password hashing with salt
- Token expiration (24 hours default)
- Bearer token in Authorization header
- Automatic token validation on protected endpoints

#### Authorization
- Multi-tenant data isolation via user_id filtering
- Users can only access their own job descriptions and candidates
- Database queries always include user_id constraint
- No cross-user data leakage possible

#### Data Privacy
- Resume content stored encrypted at rest (future)
- API keys stored in environment variables, never committed
- CORS configured for specific allowed origins
- No sensitive data in logs

### Database Design

**Key Relationships**:
- User 1:N Job Description (one user creates many jobs)
- Job Description 1:N Candidate (one job has many applicants)
- Candidate 1:1 Candidate Evaluation (one resume gets one analysis)

**Indexes**:
- User email (unique, for fast login lookups)
- Job description user_id (for filtering)
- Candidate user_id and job_description_id (for filtering)
- Evaluation candidate_id (for joins)

**Timestamps**:
- All tables have created_at timestamps
- Users and job descriptions have updated_at timestamps
- Supports audit trails and temporal queries

### Technology Stack Rationale

**Backend: FastAPI**
- Native async support for concurrent request handling
- Automatic OpenAPI documentation
- Easy integration with Python AI libraries
- Type hints with Pydantic for request/response validation
- Fast development with hot reload

**Frontend: Next.js**
- Server-side rendering capability for future SEO
- File-based routing simplifies structure
- Built-in API routes (not used, but available)
- Excellent developer experience
- TypeScript support for type safety

**Database: PostgreSQL**
- Robust relational database for production
- JSON column support for skill arrays
- Full ACID compliance
- Good performance for read-heavy workloads
- SQLite for development (zero configuration)

**AI: OpenAI GPT-4**
- Industry-leading language model
- Structured output support
- Reliable JSON mode
- Good at skill extraction and summarization
- Fallback to local model (Ollama) available

### Deployment Strategy

**Development**:
- Local Python virtual environment for backend
- npm/node for frontend development server
- SQLite database (no external dependencies)
- Hot reload enabled for rapid iteration

**Production**:
- Docker Compose for service orchestration
- Three containers: frontend, backend, database
- Shared volume for uploaded resume files
- Environment-based configuration
- PostgreSQL for data persistence
- Health checks for service readiness

### Error Handling

**Backend**:
- HTTP exceptions with appropriate status codes
- Detailed error messages in development
- Generic messages in production
- Logging for debugging
- Database transaction rollback on errors

**Frontend**:
- Try-catch blocks for API calls
- User-friendly error messages
- Automatic token refresh on 401 errors
- Loading states during async operations
- Form validation before submission

### Performance Considerations

**Bottlenecks**:
- LLM API call latency (5-15 seconds)
- PDF parsing for large documents (1-3 seconds)
- Database queries (< 100ms)

**Optimizations**:
- Async/await for concurrent operations
- Database connection pooling
- File size limits (10MB max)
- Future: Background job queue for batch processing
- Future: Caching for frequently accessed job descriptions

### Future Enhancements (Post-M2)

**Milestone 3**:
- RAG implementation with vector database (ChromaDB)
- Semantic search with sentence-transformers embeddings
- Email automation with n8n workflow
- Comprehensive test suite
- CI/CD pipeline with GitHub Actions

**Milestone 4**:
- Evaluation metrics and baseline comparisons
- Multi-job ranking for candidates
- Conversation memory for follow-up questions
- Export functionality (PDF reports)
- Advanced analytics dashboard

### Testing Strategy

**Unit Tests** (Backend):
- Model validation
- Service logic (password hashing, JWT generation)
- Resume parsing functions
- AI response parsing

**Integration Tests** (Backend):
- Authentication flow
- CRUD operations for job descriptions and candidates
- End-to-end resume upload and analysis
- Database transactions

**End-to-End Tests** (Frontend + Backend):
- User registration and login
- Complete resume screening workflow
- Dashboard filtering and navigation
- Multi-tenant data isolation

**AI Evaluation**:
- Skill extraction accuracy (F1 score)
- Match score correlation with human ratings
- Schema compliance rate
- Response latency distribution

---

**Document Version**: 1.0  
**Last Updated**: April 20, 2026  
**Milestone**: M2 - Design & Prototype
