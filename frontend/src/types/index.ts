export interface JobDescription {
  id: number;
  user_id: number;
  title: string;
  description: string;
  required_skills: string | null;
  preferred_skills: string | null;
  experience_level: string | null;
  location: string | null;
  is_active: number;
  created_at: string;
}

export interface Candidate {
  id: number;
  user_id: number;
  job_description_id: number;
  email: string;
  name: string | null;
  phone: string | null;
  resume_file_path: string;
  status: string;
  created_at: string;
}

export interface CandidateEvaluation {
  id: number;
  candidate_id: number;
  match_score: number;
  matched_skills: string[] | null;
  missing_skills: string[] | null;
  summary: string | null;
  recommended_action: string | null;
  ai_model_used: string | null;
  created_at: string;
}

export interface CandidateWithEvaluation {
  candidate: Candidate;
  evaluation: CandidateEvaluation | null;
  job_description: JobDescription;
}
