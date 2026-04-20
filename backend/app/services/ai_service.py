from openai import OpenAI
from typing import Dict, Any
import json
from ..config import settings
from ..schemas import EvaluationResult


client = OpenAI(api_key=settings.OPENAI_API_KEY)


def create_analysis_prompt(resume_text: str, job_description: str) -> str:
    return f"""You are an expert HR recruiter analyzing candidate resumes against job descriptions.

Analyze the following candidate resume against the provided job description and provide a structured evaluation.

JOB DESCRIPTION:
{job_description}

CANDIDATE RESUME:
{resume_text}

Provide your analysis in the following JSON format:
{{
    "match_score": <float between 0 and 100>,
    "matched_skills": [<list of skills from the resume that match the job requirements>],
    "missing_skills": [<list of required skills missing from the resume>],
    "summary": "<2-3 sentence summary of candidate's fit for the role>",
    "recommended_action": "<one of: 'Proceed to Interview', 'Request Additional Information', 'Reject', 'Hold for Future Opportunities'>"
}}

Be objective and thorough. Consider:
- Technical skills match
- Experience level alignment
- Soft skills and cultural fit indicators
- Education and certifications
- Overall qualifications

Respond with ONLY the JSON object, no additional text."""


def parse_ai_response(response_text: str) -> Dict[str, Any]:
    try:
        response_text = response_text.strip()
        if response_text.startswith("```json"):
            response_text = response_text[7:]
        if response_text.startswith("```"):
            response_text = response_text[3:]
        if response_text.endswith("```"):
            response_text = response_text[:-3]

        response_text = response_text.strip()
        parsed = json.loads(response_text)

        required_fields = ["match_score", "matched_skills", "missing_skills", "summary", "recommended_action"]
        for field in required_fields:
            if field not in parsed:
                raise ValueError(f"Missing required field: {field}")

        return parsed
    except json.JSONDecodeError as e:
        raise ValueError(f"Failed to parse AI response as JSON: {str(e)}")


def analyze_resume(resume_text: str, job_description: str) -> EvaluationResult:
    try:
        prompt = create_analysis_prompt(resume_text, job_description)

        response = client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": "You are an expert HR recruiter. Always respond with valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            temperature=settings.OPENAI_TEMPERATURE,
            max_tokens=1500
        )

        response_text = response.choices[0].message.content

        parsed_response = parse_ai_response(response_text)

        evaluation = EvaluationResult(
            match_score=float(parsed_response["match_score"]),
            matched_skills=parsed_response["matched_skills"],
            missing_skills=parsed_response["missing_skills"],
            summary=parsed_response["summary"],
            recommended_action=parsed_response["recommended_action"]
        )

        return evaluation

    except Exception as e:
        raise Exception(f"Error analyzing resume with AI: {str(e)}")


def analyze_resume_local(resume_text: str, job_description: str) -> EvaluationResult:
    import httpx

    try:
        prompt = create_analysis_prompt(resume_text, job_description)

        payload = {
            "model": settings.LOCAL_MODEL_NAME,
            "messages": [
                {"role": "system", "content": "You are an expert HR recruiter. Always respond with valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            "stream": False
        }

        with httpx.Client(timeout=60.0) as client:
            response = client.post(settings.LOCAL_MODEL_URL, json=payload)
            response.raise_for_status()

        response_data = response.json()
        response_text = response_data.get("message", {}).get("content", "")

        parsed_response = parse_ai_response(response_text)

        evaluation = EvaluationResult(
            match_score=float(parsed_response["match_score"]),
            matched_skills=parsed_response["matched_skills"],
            missing_skills=parsed_response["missing_skills"],
            summary=parsed_response["summary"],
            recommended_action=parsed_response["recommended_action"]
        )

        return evaluation

    except Exception as e:
        raise Exception(f"Error analyzing resume with local model: {str(e)}")
