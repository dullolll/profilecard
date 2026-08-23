import datetime

def create_card(username: str, role: str, stack: list[str]) -> str:
    """Генерирует аккуратную профильную карточку в консоли."""
    date_str = datetime.date.today().strftime("%B %Y")
    stack_str = " • ".join(stack)
    
    card = f"""
    ┌──────────────────────────────────────────┐
    │  DEV PROFILE CARD ^^                     │
    ├──────────────────────────────────────────┤
    │  User:    {username:<30} │
    │  Role:    {role:<30} │
    │  Joined:  {date_str:<30} │
    ├──────────────────────────────────────────┤
    │  Tech Stack:                             │
    │  {stack_str:<39} │
    └──────────────────────────────────────────┘
    """
    return card

if __name__ == "__main__":
    user_card = create_card(
        username="dullolll", 
        role="Fullstack Student", 
        stack=["Python", "Git", "VS Code"]
    )
    print(user_card)
