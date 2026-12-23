from database import connect, get_level


def get_top_users(limit=10):
    with connect() as db:
        users = db.execute(
            """
            SELECT user_id, xp
            FROM users
            ORDER BY xp DESC
            LIMIT ?
            """,
            (limit,)
        ).fetchall()

    return [
        {
            "user_id": user_id,
            "xp": xp,
            "level": get_level(user_id)
        }
        for user_id, xp in users
    ]


def format_leaderboard():
    users = get_top_users()

    if not users:
        return "Ainda nao existem membros no ranking."

    result = ["🏆 **ZYTHER | RANKING GLOBAL**\n"]

    for position, user in enumerate(users, start=1):
        result.append(
            f"**{position}.** <@{user['user_id']}> "
            f"— Nivel {user['level']} | {user['xp']} XP"
        )

    return "\n".join(result)
