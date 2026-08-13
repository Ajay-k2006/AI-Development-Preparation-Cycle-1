import json
from openai import OpenAI
from tools import search, fetch

client = OpenAI()

MAX = 5


def run(question):

    log = []
    evidence = ""

    for i in range(MAX):

        # Perceive
        print("Perceive")

        # Plan
        prompt = f"""
        Question: {question}
        Evidence: {evidence}

        Choose one:
        SEARCH
        STOP
        """

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        action = response.choices[0].message.content

        # Act
        try:

            if "SEARCH" in action:
                result = search(question)
                evidence = str(result)

            else:
                break

        except:
            evidence = "Tool failed. Retry."

        # Observe
        log.append({
            "iteration": i + 1,
            "action": action,
            "observation": evidence
        })

        # Success condition
        if len(evidence) > 100:
            break

    with open("logs/agent_log.json", "w") as f:
        json.dump(log, f, indent=2)

    return evidence