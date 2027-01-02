import logging

from google import genai
from google.genai import types
from pydantic import ValidationError

from app.core.config import settings
from app.models.resource import Resource
from app.schemas.resource import AdviceOut
from app.services.rule_engine import Evaluation

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = (
    "You are a cloud cost analyst. You are given a cloud resource and the "
    "findings of a rule-based checker. Explain in 2-3 plain sentences why the "
    "resource is a problem and recommend one action: STOP, DOWNSIZE, REVIEW or KEEP. "
    "Use only the data provided. Do not invent numbers or mention other resources."
)


class AdvisorUnavailable(Exception):
    """Raised when AI advice can't be produced. The rest of the app keeps working."""


def _build_prompt(resource: Resource, evaluation: Evaluation) -> str:
    return (
        f"Resource: {resource.name} ({resource.resource_type}, {resource.region})\n"
        f"Monthly cost: ${resource.monthly_cost_usd}\n"
        f"CPU utilization: {resource.cpu_utilization}%\n"
        f"Idle days: {resource.idle_days}\n"
        f"Severity from rules: {evaluation.severity}\n"
        f"Rule findings: {'; '.join(evaluation.reasons)}"
    )


def get_advice(resource: Resource, evaluation: Evaluation) -> AdviceOut:
    if not settings.gemini_api_key or not settings.gemini_model:
        raise AdvisorUnavailable("AI advisor is not configured")

    client = genai.Client(api_key=settings.gemini_api_key)
    prompt = _build_prompt(resource, evaluation)

    for attempt in (1, 2):
        try:
            response = client.models.generate_content(
                model=settings.gemini_model,
                contents=prompt,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT,
                    response_mime_type="application/json",
                    response_schema=AdviceOut,
                    temperature=0.2,
                ),
            )
            return AdviceOut.model_validate_json(response.text)
        except ValidationError:
            logger.warning("LLM returned invalid JSON (attempt %s)", attempt)
        except Exception as exc:
            logger.exception("LLM call failed")
            raise AdvisorUnavailable("AI service call failed") from exc

    raise AdvisorUnavailable("AI returned invalid output twice")