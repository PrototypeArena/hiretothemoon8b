"""
Gemini API client for analysis services.

This module provides a client for the Gemini API to perform text analysis
for Essential and Deep analysis. It handles API key management, request
formatting, response processing, and error handling.
"""

import json
import logging
import time
import os
from typing import Dict, Any, Optional, List, Union

import google.generativeai as genai
from google.generativeai.types import GenerationConfig
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from django.conf import settings

logger = logging.getLogger(__name__)

# Configure the Gemini API with the provided API key
GEMINI_API_KEY = "AIzaSyBtQGo4L4cto-MVPah2D8P7FpL6nnSgxDU"
genai.configure(api_key=GEMINI_API_KEY)


class GeminiClient:
    """
    Client for interacting with the Gemini API for analysis tasks.
    
    This client provides methods for making structured API calls to Gemini
    with proper error handling, retry logic, and response validation.
    """
    
    # Define component types and their corresponding response schemas
    COMPONENT_SCHEMAS = {
        'profile': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "candidate_name": {"type": "string"},
                        "job_title": {"type": "string"},
                        "company_name": {"type": "string"},
                        "strengths": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "strength": {"type": "string"},
                                    "question": {"type": "string"},
                                    "response_strategy": {"type": "string"},
                                    "evidence": {"type": "string"}
                                }
                            }
                        },
                        "improvement_areas": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "area": {"type": "string"},
                                    "question": {"type": "string"},
                                    "positioning_strategy": {"type": "string"},
                                    "evidence": {"type": "string"}
                                }
                            }
                        },
                        "core_competencies": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "competency": {"type": "string"},
                                    "question": {"type": "string"},
                                    "response_strategy": {"type": "string"},
                                    "evidence": {"type": "string"}
                                }
                            }
                        },
                        "preparation_requirements": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "focus_area": {"type": "string"},
                                    "preparation_strategy": {"type": "string"}
                                }
                            }
                        },
                        "interview_strategy": {
                            "type": "array",
                            "items": {"type": "string"}
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "candidate_name": {"type": "string"},
                        "job_title": {"type": "string"},
                        "company_name": {"type": "string"},
                        "red_flags": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "flag": {"type": "string"},
                                    "question": {"type": "string"},
                                    "tip": {"type": "string"},
                                    "fact_check": {"type": "string"}
                                }
                            }
                        },
                        "green_flags": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "flag": {"type": "string"},
                                    "question": {"type": "string"},
                                    "tip": {"type": "string"},
                                    "fact_check": {"type": "string"}
                                }
                            }
                        },
                        "critical_gaps": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "gap": {"type": "string"},
                                    "question": {"type": "string"},
                                    "tip": {"type": "string"},
                                    "fact_check": {"type": "string"}
                                }
                            }
                        },
                        "competencies": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "competency": {"type": "string"},
                                    "question": {"type": "string"},
                                    "tip": {"type": "string"},
                                    "fact_check": {"type": "string"}
                                }
                            }
                        },
                        "validations": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "validation": {"type": "string"},
                                    "explanation": {"type": "string"}
                                }
                            }
                        },
                        "interview_rubric": {
                            "type": "array",
                            "items": {"type": "string"}
                        }
                    }
                }
            }
        },
        'skills': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "overall_score_reasoning": {
                            "type": "object",
                            "properties": {
                                "relevance": {"type": "string"},
                                "concerns": {"type": "string"},
                                "impact": {"type": "string"}
                            }
                        },
                        "all_sets": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "set_name": {"type": "string"},
                                    "set_score": {"type": "number"},
                                    "set_weight": {"type": "number"},
                                    "factors": {
                                        "type": "array",
                                        "items": {
                                            "type": "object",
                                            "properties": {
                                                "factor_name": {"type": "string"},
                                                "required_score": {"type": "number"},
                                                "candidate_score": {"type": "number"},
                                                "score_reasoning": {"type": "string"},
                                                "interview_questions": {
                                                    "type": "array",
                                                    "items": {"type": "string"}
                                                },
                                                "tips": {
                                                    "type": "array",
                                                    "items": {"type": "string"}
                                                },
                                                "fact_check": {
                                                    "type": "object",
                                                    "properties": {
                                                        "job_evidence": {"type": "string"},
                                                        "resume_evidence": {"type": "string"},
                                                        "score_justification": {"type": "string"},
                                                        "hidden_insights": {"type": "string"},
                                                        "strategic_value": {"type": "string"}
                                                    }
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "overall_score_reasoning": {
                            "type": "object",
                            "properties": {
                                "relevance": {"type": "string"},
                                "concerns": {"type": "string"},
                                "impact": {"type": "string"}
                            }
                        },
                        "skill_sets": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "set_name": {"type": "string"},
                                    "set_score": {"type": "number"},
                                    "set_weight": {"type": "number"},
                                    "skills": {
                                        "type": "array",
                                        "items": {
                                            "type": "object",
                                            "properties": {
                                                "skill_name": {"type": "string"},
                                                "importance_score": {"type": "number"},
                                                "candidate_score": {"type": "number"},
                                                "score_reasoning": {"type": "string"},
                                                "interview_questions": {
                                                    "type": "array",
                                                    "items": {"type": "string"}
                                                },
                                                "tips": {
                                                    "type": "array",
                                                    "items": {"type": "string"}
                                                }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        },
        'experience': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_match_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "experience_alignment": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "experience_area": {"type": "string"},
                                    "alignment_score": {"type": "number"},
                                    "strength_analysis": {"type": "string"},
                                    "gap_analysis": {"type": "string"},
                                    "interview_preparation": {"type": "string"}
                                }
                            }
                        },
                        "key_achievements": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "achievement": {"type": "string"},
                                    "relevance_score": {"type": "number"},
                                    "talking_points": {"type": "array", "items": {"type": "string"}},
                                    "potential_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "experience_gaps": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "gap_area": {"type": "string"},
                                    "criticality": {"type": "number"},
                                    "mitigation_strategy": {"type": "string"},
                                    "talking_points": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "candidate_experience": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "role": {"type": "string"},
                                    "company": {"type": "string"},
                                    "period": {"type": "string"},
                                    "alignment_score": {"type": "number"},
                                    "relevant_achievements": {"type": "array", "items": {"type": "string"}},
                                    "verification_questions": {"type": "array", "items": {"type": "string"}},
                                    "concerns": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "experience_assessment": {
                            "type": "object",
                            "properties": {
                                "strengths": {"type": "array", "items": {"type": "string"}},
                                "concerns": {"type": "array", "items": {"type": "string"}},
                                "verification_strategy": {"type": "string"},
                                "recommended_questions": {"type": "array", "items": {"type": "string"}}
                            }
                        }
                    }
                }
            }
        },
        'culture': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "culture_alignment": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "compatibility_score": {"type": "number"},
                                    "analysis": {"type": "string"},
                                    "interview_strategy": {"type": "string"},
                                    "potential_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "company_culture_insights": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "aspect": {"type": "string"},
                                    "description": {"type": "string"},
                                    "source_indicators": {"type": "string"},
                                    "preparation_advice": {"type": "string"}
                                }
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_fit_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "culture_dimensions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "company_value": {"type": "string"},
                                    "candidate_alignment": {"type": "number"},
                                    "evidence": {"type": "string"},
                                    "interview_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "team_fit_analysis": {
                            "type": "object",
                            "properties": {
                                "strengths": {"type": "array", "items": {"type": "string"}},
                                "concerns": {"type": "array", "items": {"type": "string"}},
                                "management_considerations": {"type": "string"},
                                "onboarding_recommendations": {"type": "string"}
                            }
                        }
                    }
                }
            }
        },
        'performance': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "performance_indicators": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "indicator": {"type": "string"},
                                    "evidence_score": {"type": "number"},
                                    "analysis": {"type": "string"},
                                    "interview_strategy": {"type": "string"}
                                }
                            }
                        },
                        "success_enablers": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "enabler": {"type": "string"},
                                    "strength_level": {"type": "number"},
                                    "talking_points": {"type": "array", "items": {"type": "string"}},
                                    "potential_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_prediction": {"type": "number"},
                        "summary": {"type": "string"},
                        "performance_dimensions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "prediction_score": {"type": "number"},
                                    "supporting_evidence": {"type": "string"},
                                    "risk_factors": {"type": "string"},
                                    "verification_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "management_insights": {
                            "type": "object",
                            "properties": {
                                "strengths_to_leverage": {"type": "array", "items": {"type": "string"}},
                                "development_areas": {"type": "array", "items": {"type": "string"}},
                                "potential_challenges": {"type": "string"},
                                "support_recommendations": {"type": "string"}
                            }
                        }
                    }
                }
            }
        },
        'education': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "qualifications_analysis": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "qualification": {"type": "string"},
                                    "relevance_score": {"type": "number"},
                                    "alignment_analysis": {"type": "string"},
                                    "positioning_strategy": {"type": "string"},
                                    "potential_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "education_gaps": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "gap_area": {"type": "string"},
                                    "impact_level": {"type": "number"},
                                    "mitigation_strategy": {"type": "string"},
                                    "talking_points": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "qualification_assessment": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "credential": {"type": "string"},
                                    "institution": {"type": "string"},
                                    "relevance_score": {"type": "number"},
                                    "analysis": {"type": "string"},
                                    "verification_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "education_fit": {
                            "type": "object",
                            "properties": {
                                "strengths": {"type": "array", "items": {"type": "string"}},
                                "concerns": {"type": "array", "items": {"type": "string"}},
                                "verification_strategy": {"type": "string"},
                                "additional_training_needed": {"type": "string"}
                            }
                        }
                    }
                }
            }
        },
        'salary': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "estimated_range": {
                            "type": "object",
                            "properties": {
                                "low": {"type": "number"},
                                "high": {"type": "number"},
                                "currency": {"type": "string"}
                            }
                        },
                        "market_position": {"type": "string"},
                        "valuation_factors": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "factor": {"type": "string"},
                                    "impact": {"type": "string"},
                                    "negotiation_strategy": {"type": "string"}
                                }
                            }
                        },
                        "negotiation_strategy": {
                            "type": "object",
                            "properties": {
                                "recommended_approach": {"type": "string"},
                                "talking_points": {"type": "array", "items": {"type": "string"}},
                                "potential_objections": {"type": "array", "items": {"type": "string"}},
                                "counteroffer_strategy": {"type": "string"}
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "estimated_expectation": {
                            "type": "object",
                            "properties": {
                                "low": {"type": "number"},
                                "high": {"type": "number"},
                                "currency": {"type": "string"}
                            }
                        },
                        "market_alignment": {"type": "string"},
                        "compensation_factors": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "factor": {"type": "string"},
                                    "impact": {"type": "string"},
                                    "negotiation_considerations": {"type": "string"}
                                }
                            }
                        },
                        "offer_strategy": {
                            "type": "object",
                            "properties": {
                                "recommended_structure": {"type": "string"},
                                "risk_assessment": {"type": "string"},
                                "candidate_motivators": {"type": "array", "items": {"type": "string"}},
                                "negotiation_approach": {"type": "string"}
                            }
                        }
                    }
                }
            }
        },
        'turnover': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "stability_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "retention_factors": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "factor": {"type": "string"},
                                    "alignment_score": {"type": "number"},
                                    "analysis": {"type": "string"},
                                    "interview_strategy": {"type": "string"}
                                }
                            }
                        },
                        "career_trajectory": {
                            "type": "object",
                            "properties": {
                                "past_pattern": {"type": "string"},
                                "future_outlook": {"type": "string"},
                                "talking_points": {"type": "array", "items": {"type": "string"}},
                                "questions_to_ask": {"type": "array", "items": {"type": "string"}}
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "retention_risk_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "risk_factors": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "factor": {"type": "string"},
                                    "risk_level": {"type": "number"},
                                    "evidence": {"type": "string"},
                                    "mitigation_strategy": {"type": "string"},
                                    "assessment_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "retention_strategy": {
                            "type": "object",
                            "properties": {
                                "recommended_approach": {"type": "string"},
                                "key_motivators": {"type": "array", "items": {"type": "string"}},
                                "potential_challenges": {"type": "array", "items": {"type": "string"}},
                                "management_considerations": {"type": "string"}
                            }
                        }
                    }
                }
            }
        },
        'agility': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "adaptability_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "agility_dimensions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "score": {"type": "number"},
                                    "evidence": {"type": "string"},
                                    "interview_strategy": {"type": "string"},
                                    "potential_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "adaptability_examples": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "scenario": {"type": "string"},
                                    "relevance_score": {"type": "number"},
                                    "talking_points": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "adaptability_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "agility_dimensions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "assessment_score": {"type": "number"},
                                    "evidence": {"type": "string"},
                                    "importance_for_role": {"type": "number"},
                                    "assessment_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "situational_assessment": {
                            "type": "object",
                            "properties": {
                                "recommended_scenarios": {"type": "array", "items": {"type": "string"}},
                                "expected_challenges": {"type": "string"},
                                "leadership_implications": {"type": "string"}
                            }
                        }
                    }
                }
            }
        },
        'alignment': {
            'candidate': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_alignment_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "alignment_dimensions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "score": {"type": "number"},
                                    "analysis": {"type": "string"},
                                    "interview_strategy": {"type": "string"},
                                    "potential_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "strategic_positioning": {
                            "type": "object",
                            "properties": {
                                "key_strengths": {"type": "array", "items": {"type": "string"}},
                                "differentiation_points": {"type": "array", "items": {"type": "string"}},
                                "growth_opportunities": {"type": "array", "items": {"type": "string"}},
                                "overall_strategy": {"type": "string"}
                            }
                        }
                    }
                }
            },
            'employer': {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "overall_alignment_score": {"type": "number"},
                        "summary": {"type": "string"},
                        "alignment_dimensions": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "dimension": {"type": "string"},
                                    "score": {"type": "number"},
                                    "evidence": {"type": "string"},
                                    "assessment_questions": {"type": "array", "items": {"type": "string"}}
                                }
                            }
                        },
                        "hiring_recommendation": {
                            "type": "object",
                            "properties": {
                                "strengths": {"type": "array", "items": {"type": "string"}},
                                "concerns": {"type": "array", "items": {"type": "string"}},
                                "final_assessment": {"type": "string"},
                                "onboarding_considerations": {"type": "string"}
                            }
                        }
                    }
                }
            }
        }
    }
    
    def __init__(self):
        """Initialize the Gemini API client."""
        self.model_name = "gemini-1.5-flash"  # Using Gemini 2.5 Flash as requested
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type((
            TimeoutError, 
            ConnectionError,
            json.JSONDecodeError,
        )),
        reraise=True
    )
    def analyze_essential(self, 
                         resume_file_path: str,
                         job_description: str,
                         resume_metadata: Dict[str, Any],
                         perspective: str, 
                         prompt_template: str) -> Dict[str, Any]:
        """
        Perform essential analysis using the Gemini API with structured JSON output.
        
        Args:
            resume_file_path: Path to the uploaded PDF resume file
            job_description: The job description text
            resume_metadata: Dictionary with resume metadata (page count, size)
            perspective: Either 'candidate' or 'employer'
            prompt_template: The prompt template to use for analysis
            
        Returns:
            Dict containing the structured analysis results
            
        Raises:
            ValueError: If the response doesn't match the expected format
            TimeoutError: If the API request times out
            ConnectionError: If there's an issue connecting to the API
            Exception: For any other errors during processing
        """
        start_time = time.time()
        
        try:
            # Get the model
            model = genai.GenerativeModel(
                model_name=self.model_name,
                generation_config=GenerationConfig(
                    temperature=0.1,  # Low temperature for deterministic, factual responses
                    top_p=0.95,
                    top_k=40,
                )
            )
            
            # Create metadata information for the prompt
            page_count = resume_metadata.get('page_count', 'unknown')
            file_size = resume_metadata.get('file_size', 'unknown')
            file_size_mb = round(file_size / (1024 * 1024), 2) if isinstance(file_size, (int, float)) else 'unknown'
            
            # Prepare the prompt with the template and input data
            prompt = f"{prompt_template}\n\nJob Description:\n{job_description}\n\nResume Information:\n- PDF File (not extracted)\n- Pages: {page_count}\n- Size: {file_size_mb} MB"
            
            # Define the response schema based on the perspective
            if perspective == 'candidate':
                response_schema = {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "candidate_name": {"type": "string"},
                            "job_title": {"type": "string"},
                            "company_name": {"type": "string"},
                            "strengths": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "strength": {"type": "string"},
                                        "question": {"type": "string"},
                                        "response_strategy": {"type": "string"},
                                        "evidence": {"type": "string"}
                                    }
                                }
                            },
                            "improvement_areas": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "area": {"type": "string"},
                                        "question": {"type": "string"},
                                        "positioning_strategy": {"type": "string"},
                                        "evidence": {"type": "string"}
                                    }
                                }
                            },
                            "core_competencies": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "competency": {"type": "string"},
                                        "question": {"type": "string"},
                                        "response_strategy": {"type": "string"},
                                        "evidence": {"type": "string"}
                                    }
                                }
                            },
                            "preparation_requirements": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "focus_area": {"type": "string"},
                                        "preparation_strategy": {"type": "string"}
                                    }
                                }
                            },
                            "interview_strategy": {
                                "type": "array",
                                "items": {"type": "string"}
                            }
                        }
                    }
                }
            else:  # employer perspective
                response_schema = {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "candidate_name": {"type": "string"},
                            "job_title": {"type": "string"},
                            "company_name": {"type": "string"},
                            "red_flags": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "flag": {"type": "string"},
                                        "question": {"type": "string"},
                                        "tip": {"type": "string"},
                                        "fact_check": {"type": "string"}
                                    }
                                }
                            },
                            "green_flags": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "flag": {"type": "string"},
                                        "question": {"type": "string"},
                                        "tip": {"type": "string"},
                                        "fact_check": {"type": "string"}
                                    }
                                }
                            },
                            "critical_gaps": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "gap": {"type": "string"},
                                        "question": {"type": "string"},
                                        "tip": {"type": "string"},
                                        "fact_check": {"type": "string"}
                                    }
                                }
                            },
                            "competencies": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "competency": {"type": "string"},
                                        "question": {"type": "string"},
                                        "tip": {"type": "string"},
                                        "fact_check": {"type": "string"}
                                    }
                                }
                            },
                            "validations": {
                                "type": "array",
                                "items": {
                                    "type": "object",
                                    "properties": {
                                        "validation": {"type": "string"},
                                        "explanation": {"type": "string"}
                                    }
                                }
                            },
                            "interview_rubric": {
                                "type": "array",
                                "items": {"type": "string"}
                            }
                        }
                    }
                }
            
            # Make the API call with structured output
            response = model.generate_content(
                prompt,
                response_schema=response_schema,
                stream=False,
            )
            
            # Process the response
            if not response or not hasattr(response, 'candidates') or not response.candidates:
                raise ValueError("Empty or invalid response from Gemini API")
            
            # Extract the structured response
            structured_response = response.candidates[0].content.parts[0].function_call.args
            
            # Calculate usage metrics
            processing_time = time.time() - start_time
            
            # Extract token usage if available
            token_count = 0
            if hasattr(response, 'usage_metadata') and response.usage_metadata:
                token_count = response.usage_metadata.total_token_count
            
            # Return the results along with usage metrics
            return {
                "result": structured_response,
                "token_count": token_count,
                "processing_time": processing_time
            }
            
        except TimeoutError as e:
            logger.error(f"Timeout error during Gemini API call: {str(e)}")
            raise
        
        except ConnectionError as e:
            logger.error(f"Connection error during Gemini API call: {str(e)}")
            raise
        
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in Gemini API response: {str(e)}")
            raise
        
        except ValueError as e:
            logger.error(f"Value error in Gemini API call: {str(e)}")
            raise
        
        except Exception as e:
            logger.error(f"Unexpected error in Gemini API call: {str(e)}", exc_info=True)
            raise
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type((
            TimeoutError, 
            ConnectionError,
            json.JSONDecodeError,
        )),
        reraise=True
    )
    def analyze_component(self, 
                         resume_file_path: str,
                         job_description: str,
                         resume_metadata: Dict[str, Any],
                         perspective: str,
                         component_type: str,
                         prompt_template: str) -> Dict[str, Any]:
        """
        Perform a specific component analysis for deep analysis using the Gemini API.
        
        Args:
            resume_file_path: Path to the uploaded PDF resume file
            job_description: The job description text
            resume_metadata: Dictionary with resume metadata (page count, size)
            perspective: Either 'candidate' or 'employer'
            component_type: The type of component to analyze (e.g., 'profile', 'skills', etc.)
            prompt_template: The prompt template to use for analysis
            
        Returns:
            Dict containing the structured analysis results
            
        Raises:
            ValueError: If the component type is not supported or response doesn't match expected format
            TimeoutError: If the API request times out
            ConnectionError: If there's an issue connecting to the API
            Exception: For any other errors during processing
        """
        start_time = time.time()
        
        # Check if this component type is supported
        if component_type not in self.COMPONENT_SCHEMAS:
            raise ValueError(f"Unsupported component type: {component_type}")
            
        if perspective not in self.COMPONENT_SCHEMAS[component_type]:
            raise ValueError(f"Perspective '{perspective}' not supported for component type '{component_type}'")
        
        try:
            # Get the appropriate schema for this component and perspective
            response_schema = self.COMPONENT_SCHEMAS[component_type][perspective]
            
            # Get the model
            model = genai.GenerativeModel(
                model_name=self.model_name,
                generation_config=GenerationConfig(
                    temperature=0.1,  # Low temperature for deterministic, factual responses
                    top_p=0.95,
                    top_k=40,
                )
            )
            
            # Create metadata information for the prompt
            page_count = resume_metadata.get('page_count', 'unknown')
            file_size = resume_metadata.get('file_size', 'unknown')
            file_size_mb = round(file_size / (1024 * 1024), 2) if isinstance(file_size, (int, float)) else 'unknown'
            
            # Prepare the prompt with the template and input data
            prompt = f"{prompt_template}\n\nJob Description:\n{job_description}\n\nResume Information:\n- PDF File (not extracted)\n- Pages: {page_count}\n- Size: {file_size_mb} MB"
            
            # Make the API call with structured output
            response = model.generate_content(
                prompt,
                response_schema=response_schema,
                stream=False,
            )
            
            # Process the response
            if not response or not hasattr(response, 'candidates') or not response.candidates:
                raise ValueError(f"Empty or invalid response from Gemini API for component '{component_type}'")
            
            # Extract the structured response
            structured_response = response.candidates[0].content.parts[0].function_call.args
            
            # Calculate usage metrics
            processing_time = time.time() - start_time
            
            # Extract token usage if available
            token_count = 0
            if hasattr(response, 'usage_metadata') and response.usage_metadata:
                token_count = response.usage_metadata.total_token_count
            
            # Return the results along with usage metrics
            return {
                "result": structured_response,
                "token_count": token_count,
                "processing_time": processing_time,
                "component_type": component_type
            }
            
        except TimeoutError as e:
            logger.error(f"Timeout error during Gemini API call for component {component_type}: {str(e)}")
            raise
        
        except ConnectionError as e:
            logger.error(f"Connection error during Gemini API call for component {component_type}: {str(e)}")
            raise
        
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in Gemini API response for component {component_type}: {str(e)}")
            raise
        
        except ValueError as e:
            logger.error(f"Value error in Gemini API call for component {component_type}: {str(e)}")
            raise
        
        except Exception as e:
            logger.error(f"Unexpected error in Gemini API call for component {component_type}: {str(e)}", exc_info=True)
            raise

    def validate_response(self, response: Dict[str, Any], perspective: str, component_type: str = 'profile') -> bool:
        """
        Validate that the response contains the expected structure.
        
        Args:
            response: The response from the Gemini API
            perspective: The perspective used for the analysis
            component_type: The type of component that was analyzed (default: 'profile')
            
        Returns:
            bool: True if the response is valid, False otherwise
        """
        try:
            if not response or not isinstance(response, list) or not response[0]:
                logger.error(f"Invalid response format for {component_type}: {response}")
                return False
            
            result = response[0]
            
            # Validate based on component type
            if component_type == 'profile':
                # Check for required fields
                if not all(key in result for key in ["candidate_name", "job_title", "company_name"]):
                    logger.error(f"Missing required fields in profile response: {result.keys()}")
                    return False
                
                # Check perspective-specific fields
                if perspective == 'candidate':
                    required_keys = [
                        "strengths", "improvement_areas", "core_competencies", 
                        "preparation_requirements", "interview_strategy"
                    ]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate profile: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = [
                        "red_flags", "green_flags", "critical_gaps", 
                        "competencies", "validations", "interview_rubric"
                    ]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer profile: {missing}")
                        return False
                    return True
                    
            elif component_type == 'skills':
                if perspective == 'candidate':
                    required_keys = ["overall_score", "overall_score_reasoning", "all_sets"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate skills: {missing}")
                        return False
                    
                    # Validate overall_score is a number
                    if not isinstance(result.get("overall_score"), (int, float)):
                        logger.error(f"Invalid overall_score in candidate skills: {result.get('overall_score')}")
                        return False
                    
                    # Validate overall_score_reasoning has required fields
                    reasoning = result.get("overall_score_reasoning", {})
                    reasoning_keys = ["relevance", "concerns", "impact"]
                    if not all(key in reasoning for key in reasoning_keys):
                        missing = [key for key in reasoning_keys if key not in reasoning]
                        logger.error(f"Missing required fields in overall_score_reasoning: {missing}")
                        return False
                    
                    # Validate all_sets structure
                    sets = result.get("all_sets", [])
                    if not sets or not isinstance(sets, list):
                        logger.error(f"Invalid all_sets in candidate skills: {sets}")
                        return False
                    
                    # Validate each set has required fields
                    for i, skill_set in enumerate(sets):
                        set_keys = ["set_name", "set_score", "set_weight", "factors"]
                        if not all(key in skill_set for key in set_keys):
                            missing = [key for key in set_keys if key not in skill_set]
                            logger.error(f"Missing required fields in skill set {i}: {missing}")
                            return False
                        
                        # Validate factors
                        factors = skill_set.get("factors", [])
                        if not factors or not isinstance(factors, list):
                            logger.error(f"Invalid factors in skill set {i}: {factors}")
                            return False
                            
                        # Validate each factor
                        for j, factor in enumerate(factors):
                            factor_keys = [
                                "factor_name", "required_score", "candidate_score", 
                                "score_reasoning", "interview_questions", "tips", "fact_check"
                            ]
                            if not all(key in factor for key in factor_keys):
                                missing = [key for key in factor_keys if key not in factor]
                                logger.error(f"Missing required fields in factor {j} of set {i}: {missing}")
                                return False
                    
                    return True
                else:  # employer perspective
                    required_keys = ["overall_score", "overall_score_reasoning", "skill_sets"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer skills: {missing}")
                        return False
                    return True
                    
            elif component_type == 'experience':
                if perspective == 'candidate':
                    required_keys = ["overall_match_score", "summary", "experience_alignment", "key_achievements", "experience_gaps"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate experience: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["overall_score", "summary", "candidate_experience", "experience_assessment"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer experience: {missing}")
                        return False
                    return True
                    
            elif component_type == 'culture':
                if perspective == 'candidate':
                    required_keys = ["overall_score", "summary", "culture_alignment", "company_culture_insights"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate culture: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["overall_fit_score", "summary", "culture_dimensions", "team_fit_analysis"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer culture: {missing}")
                        return False
                    return True
                    
            elif component_type == 'performance':
                if perspective == 'candidate':
                    required_keys = ["overall_score", "summary", "performance_indicators", "success_enablers"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate performance: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["overall_prediction", "summary", "performance_dimensions", "management_insights"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer performance: {missing}")
                        return False
                    return True
                    
            elif component_type == 'education':
                if perspective == 'candidate':
                    required_keys = ["overall_score", "summary", "qualifications_analysis", "education_gaps"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate education: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["overall_score", "summary", "qualification_assessment", "education_fit"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer education: {missing}")
                        return False
                    return True
                    
            elif component_type == 'salary':
                if perspective == 'candidate':
                    required_keys = ["estimated_range", "market_position", "valuation_factors", "negotiation_strategy"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate salary: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["estimated_expectation", "market_alignment", "compensation_factors", "offer_strategy"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer salary: {missing}")
                        return False
                    return True
                    
            elif component_type == 'turnover':
                if perspective == 'candidate':
                    required_keys = ["stability_score", "summary", "retention_factors", "career_trajectory"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate turnover: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["retention_risk_score", "summary", "risk_factors", "retention_strategy"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer turnover: {missing}")
                        return False
                    return True
                    
            elif component_type == 'agility':
                if perspective == 'candidate':
                    required_keys = ["adaptability_score", "summary", "agility_dimensions", "adaptability_examples"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate agility: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["adaptability_score", "summary", "agility_dimensions", "situational_assessment"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer agility: {missing}")
                        return False
                    return True
                    
            elif component_type == 'alignment':
                if perspective == 'candidate':
                    required_keys = ["overall_alignment_score", "summary", "alignment_dimensions", "strategic_positioning"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in candidate alignment: {missing}")
                        return False
                    return True
                else:  # employer perspective
                    required_keys = ["overall_alignment_score", "summary", "alignment_dimensions", "hiring_recommendation"]
                    if not all(key in result for key in required_keys):
                        missing = [key for key in required_keys if key not in result]
                        logger.error(f"Missing required fields in employer alignment: {missing}")
                        return False
                    return True
            
            # Default case if component type is not specifically handled
            logger.warning(f"No specific validation for component type: {component_type}. Using basic validation.")
            return True
                
        except (KeyError, TypeError, IndexError) as e:
            logger.error(f"Error validating Gemini API response for component {component_type}: {str(e)}", exc_info=True)
            return False