def next_difficulty(current, correct):
    levels = ["easy", "medium", "hard"]
    index = levels.index(current)

    if correct and index < 2:
        return levels[index + 1]
    elif not correct and index > 0:
        return levels[index - 1]
    return current


def get_badge(score):
    if score >= 90:
        return "Expert 🏆"
    elif score >= 75:
        return "Advanced 🟣"
    elif score >= 50:
        return "Intermediate 🔵"
    else:
        return "Beginner 🟢"


def predict_level(score):
    if score >= 80:
        return "Placement Ready"
    elif score >= 50:
        return "Almost Ready"
    else:
        return "Needs Improvement"
