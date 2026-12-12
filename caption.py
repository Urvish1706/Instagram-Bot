def generate_caption(topic, hashtags=""):
    topic = topic.strip()

    if not topic:
        return "Please enter a topic."

    return (
        f"✨ {topic}\n\n"
        "Making every moment count! ❤️\n\n"
        f"{hashtags}"
    )