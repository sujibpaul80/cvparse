from app.core.openai_client import client
import json

def parse_cv_with_ai(cv_text: str) -> dict:
    prompt = f"""
You are an AI resume parsing engine.

Extract ALL possible information from the resume text below.
Return ONLY valid JSON. No explanations. No markdown. No comments.

STRICTLY follow this JSON schema:

{{
  "personal_information": {{
    "full_name": "",
    "professional_title": "",
    "phone_number": "",
    "email": "",
    "address": {{
      "street": "",
      "city": "",
      "county": ""
      "postal_code": "",
      "country": "",
    }},
    "online_profiles": {{
      "linkedin": "",
      "portfolio": "",
      "website": "",
      "github": "",
      "other": []
    }},
    "communication": {{
      "verbal": "",
      "written": "",
      "listening": ""
    }},
    "languages": [],
    "hobbies_and_interests": [],
    "driving_licence": "",
    "availability": {{
      "immediate": false,
      "notice_period": "",
      "preferred_locations": []
    }}
  }},
  "professional_summary": "",
  "key_skills": {{
    "technical_skills": [],
    "core_skills": [],
    "industry_specific_skills": []
  }},
  "work_experience": [
    {{
      "job_title": "",
      "company_name": "",
      "location": "",
      "employment_type": "",
      "date_range": {{
        "start_date": "",
        "end_date": ""
      }},
      "responsibilities": [{{
        "responsibility": "",
        "daily_duties":[]
      }}]
    }}
  ],
  "education": [
    {{
      "degree_or_certification": "",
      "institution_name": "",
      "specialization": "",
      "year_of_completion": ""
    }}
  ],
  "certifications_and_training": [
    {{
      "certification_name": "",
      "issuing_organization": "",
      "year": ""
    }}
  ],
  "projects": [
    {{
      "project_title": "",
      "description": "",
      "tools_and_technologies": []
    }}
  ]
}}

Rules you MUST follow:
- Use empty strings "" if data is missing
- Use empty arrays [] if data is missing
- Do NOT invent fake data
- Normalize dates where possible (YYYY or YYYY-MM)
- Deduplicate skills and tools
- Extract multiple entries where applicable
- Each bullet is preserved as a full sentence
- No splitting, keep full sentences
- No truncation
- JSON must be parsable using json.loads()

Resume Text:
\"\"\"{cv_text}\"\"\"
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        # model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": "You are a resume parser that outputs ONLY valid JSON."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={"type": "json_object"}  #  forces valid JSON
    )

    try:
        return response.choices[0].message.content
    except Exception:
        raise ValueError("Invalid response returned by OpenAI")
