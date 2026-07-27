import re
import logging
from brain import Brain
from memory import Memory
from tools.registry import get_all_tools

logger = logging.getLogger(__name__)

MAX_STEPS = 10  # Increased for complex chains
MAX_RETRIES = 2 # Retries per tool if it fails

class CognitiveAgent:
    def __init__(self):
        self.brain = Brain()
        self.memory = Memory()
        self.history = []  # short-term conversation memory

    def _remember_if_useful(self, user_input: str):
        triggers = ["i am", "i'm", "my name", "i like", "i prefer", "i work", "remember", "i live", "forget"]
        if "forget" in user_input.lower():
            # Simplistic forget trigger
            self.memory.delete_memory(user_input)
            return
            
        if any(t in user_input.lower() for t in triggers):
            self.memory.add(user_input)

    def _substitute_placeholders(self, text: str, step_results: list) -> str:
        """Replace {{step_N_result}} with the actual output of that earlier step."""
        if not isinstance(text, str):
            return text
            
        def _replace(match):
            idx = int(match.group(1)) - 1
            if 0 <= idx < len(step_results):
                return str(step_results[idx]["output"])
            return match.group(0)
        return re.sub(r"\{\{step_(\d+)_result\}\}", _replace, text)

    def chat(self, user_input: str) -> str:
        # 1. PERCEIVE + REMEMBER
        self._remember_if_useful(user_input)

        # 2. RECALL relevant long-term memory
        memories = self.memory.recall(user_input)
        
        # Also let's check for specific command matching
        if user_input.lower().strip() == "what do you remember about me?":
            all_mems = self.memory.all_memories()
            mem_text = "\n".join(f"- {m}" for m in all_mems) if all_mems else "I don't have any long-term memories stored yet."
            reply = f"Here is what I remember:\n{mem_text}"
            self.history.append({"role": "user", "content": user_input})
            self.history.append({"role": "assistant", "content": reply})
            return reply

        # 3. PLAN -- brain breaks instruction into ordered steps
        plan = self.brain.plan(user_input, memories, self.history)
        plan = plan[:MAX_STEPS]

        # 4. ACT -- execute each step in order
        step_results = []
        tools = get_all_tools()
        
        for step_idx, step in enumerate(plan):
            action = step.get("action", "answer")
            raw_input = step.get("input", "")
            
            output = ""
            for attempt in range(MAX_RETRIES):
                resolved_input = self._substitute_placeholders(raw_input, step_results)
                
                try:
                    if action in tools:
                        logger.info(f"Executing step {step_idx+1}: {action} with input: {resolved_input}")
                        output = tools[action]["fn"](resolved_input)
                        break # Success
                    else:
                        output = resolved_input  # plain "answer" step
                        break # Success
                except Exception as e:
                    logger.warning(f"Attempt {attempt+1} failed for {action}: {e}")
                    output = f"Error: {e}"
                    if attempt == MAX_RETRIES - 1:
                        output += " (Max retries reached)"
            
            step_results.append({"action": action, "input": resolved_input, "output": output})

        # 5. SYNTHESIZE -- one natural reply covering everything that happened
        final_reply = self.brain.synthesize(user_input, step_results, self.history)

        # 6. Update short-term memory
        self.history.append({"role": "user", "content": user_input})
        self.history.append({"role": "assistant", "content": final_reply})
        self.history = self.history[-20:] # Keep last 20 messages

        return final_reply
