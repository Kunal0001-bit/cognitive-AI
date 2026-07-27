import json
import logging
from groq import Groq
from config import GROQ_API_KEY
from tools.registry import get_all_tools

logger = logging.getLogger(__name__)
MODEL = "llama-3.3-70b-versatile"

class Brain:
    def __init__(self):
        if not GROQ_API_KEY or "paste_your" in GROQ_API_KEY:
            raise ValueError(
                "Missing GROQ_API_KEY. Update your .env file with a valid "
                "free key from https://console.groq.com"
            )
        self.client = Groq(api_key=GROQ_API_KEY)

    def plan(self, user_input: str, memories: list, history: list) -> list:
        tools = get_all_tools()
        tool_list = "\n".join(
            f"- {name}: {info['description']}" for name, info in tools.items()
        )
        memory_context = "\n".join(f"- {m}" for m in memories) if memories else "None yet."

        system_prompt = f"""You are the planning core of an advanced desktop AI operating system.
You control applications, browser, n8n, files, and more.

Relevant memories about the user:
{memory_context}

Available tools:
{tool_list}

Break the user's instruction into an ordered list of steps needed to fully complete it. 
If a later step needs the result of an earlier step, reference it exactly as {{{{step_N_result}}}} inside that step's "input" (N = 1-indexed step number).
If the request is a simple question or doesn't require a tool, use the action "answer" and provide the answer in the "input".

Respond ONLY with valid JSON -- a list of steps, no other text:
[
  {{"action": "tool_name_or_answer", "input": "..."}},
  ...
]
"""
        messages = [{"role": "system", "content": system_prompt}] + history + [
            {"role": "user", "content": user_input}
        ]

        try:
            response = self.client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.2,
            )
            raw = response.choices[0].message.content.strip()
            # Clean up potential markdown formatting
            if raw.startswith("```json"):
                raw = raw[7:]
            if raw.endswith("```"):
                raw = raw[:-3]
            raw = raw.strip()
            
            logger.debug(f"Brain raw plan output:\n{raw}")
            
            plan = json.loads(raw)
            if isinstance(plan, dict):
                plan = [plan]
            return plan
        except json.JSONDecodeError as e:
            logger.error(f"Brain failed to output valid JSON: {e}")
            return [{"action": "answer", "input": "I encountered an error formatting my plan. Let me try answering directly: " + raw}]
        except Exception as e:
            logger.error(f"Brain API error: {e}")
            return [{"action": "answer", "input": f"API Error: {e}"}]

    def synthesize(self, user_input: str, step_results: list, history: list) -> str:
        results_text = "\n".join(
            f"Step {i+1} ({r['action']}): {r['output']}" for i, r in enumerate(step_results)
        )

        messages = [
            {"role": "system", "content": "You are a professional desktop AI assistant. "
                                           "Summarize the execution results naturally. "
                                           "Explain any errors clearly. Do not repeat raw JSON or raw tool output verbatim if it's too long, just give a helpful summary."}
        ] + history + [
            {"role": "user", "content": user_input},
            {"role": "system", "content": f"Execution results:\n{results_text}"},
        ]

        try:
            response = self.client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.5,
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            logger.error(f"Synthesis error: {e}")
            return f"I executed the steps, but encountered an error synthesizing the final reply: {e}"
