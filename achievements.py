ACHIEVEMENTS = {
    "first_steps": {
        "name": "Primeiros Passos",
        "description": "Alcance 100 XP",
        "required_xp": 100,
        "emoji": "🌟"
    },
    "rising_star": {
        "name": "Estrela em Ascensao",
        "description": "Alcance 500 XP",
        "required_xp": 500,
        "emoji": "🚀"
    },
    "elite": {
        "name": "Elite ZYTHER",
        "description": "Alcance 1000 XP",
        "required_xp": 1000,
        "emoji": "👑"
    },
    "legend": {
        "name": "Lenda Digital",
        "description": "Alcance 5000 XP",
        "required_xp": 5000,
        "emoji": "⚡"
    }
}


def get_achievements(xp):
    unlocked = []

    for achievement in ACHIEVEMENTS.values():
        if xp >= achievement["required_xp"]:
            unlocked.append(achievement)

    return unlocked
