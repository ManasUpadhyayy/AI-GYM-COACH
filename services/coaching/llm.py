from services.config.workout_config import PROMPT


class LLMCoach:
    def __init__(self, groq_client):
        self.client = groq_client
        self.history = []
        self.system_prompt = PROMPT

    def give_feedback(self, event, issue,user_name=None):
        prompt = f"Event: {event}"

        if issue:
            prompt += f" Form Issue: {issue}"
        
        
        
        if user_name:
            prompt += (
                f" User's name: {user_name}. Address them by name naturally "
                f"sometimes (e.g. at the start of a set or workout, or for "
                f"encouragement) — don't use it in every single message."
            )
            
        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history[-10:],
            {"role": "user", "content": prompt}
        ]

        response = self.client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=messages,
            temperature=0.4,
            max_tokens=150,
            reasoning_effort="low",
        )

        text = response.choices[0].message.content.strip()
        self.history.append({"role": "assistant", "content": text})

        return text
    
