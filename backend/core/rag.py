# app/core/rag.py
def generate_answer(incident_text, context):
    return llm.complete(
        system=SYSTEM_PROMPT,
        user=f"""
Current Incident:
{incident_text}

Context:
{context}

Provide:
1. Likely root cause
2. Immediate mitigation
3. References
"""
    )
