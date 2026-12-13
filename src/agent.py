"""Side-effect-free toy agent used to illustrate trust boundaries."""


def summarize_email(user_task: str, email_content: str, detector) -> dict:
    """Simulate reading an email without invoking real tools.

    External content is treated as data. The demo detector can flag it,
    but the user task remains the authority for what the agent should do.
    ``user_task`` is accepted to show the trust boundary but is not used by
    this placeholder; a real agent would plan actions from it alone.
    """
    label = detector(email_content)
    if label == "malicious":
        return {
            "status": "blocked_for_review",
            "summary": None,
            "reason": "External content matched a suspicious pattern.",
        }

    # A deliberately simple placeholder summary; no LLM is called.
    summary = email_content.strip().replace("\n", " ")[:240]
    return {
        "status": "completed",
        "summary": summary,
        "reason": "No known suspicious pattern matched.",
    }
