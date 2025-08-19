# generative_ai_simulation.py

def format_advice(conclusions, user_name="there"):
    """
    Takes the logical conclusions from the expert system and turns them
    into user-friendly, conversational advice. This simulates a generative AI.
    """
    if not conclusions:
        return "Based on your input, I don't have any specific advice right now. Please provide more details for a full analysis!"

    intro = f"Hi {user_name}, I've analyzed your financial situation. Here is your personalized plan to help you take control of your money:\n"
    advice_points = []

    advice_map = {
        # Foundational Budgeting
        "advice_reduce_spending": "Your expenses are higher than your income. This is a critical first step to fix! Let's find areas where we can cut back. I'll suggest some specific ways below.",
        "allocate_surplus": "Great news! Your income is higher than your expenses. This is a fantastic position to be in. Let's make a plan for that surplus to build your wealth.",
        "recommend_50_30_20_rule": "As you're getting started, I recommend the popular **50/30/20 rule**: 50% of your income for needs (rent, groceries), 30% for wants (hobbies, dining out), and 20% for savings and debt repayment. It’s a simple yet powerful framework.",

        # Expense Management
        "advice_no_spend_challenge": "To curb non-essential spending, try a 'no-spend challenge' for a week. Only buy absolute necessities. It’s a great way to reset your spending habits.",
        "advice_meal_prep": "You're spending a lot on dining out. Have you considered meal prepping? Planning and cooking your meals for the week can save you a significant amount of money and is often healthier!",
        "advice_review_subscriptions": "It looks like subscription services are costing you a fair bit. Take 15 minutes to review all your subscriptions and cancel any you don't use regularly. You might be surprised how much you save!",

        # Savings and Investment
        "priority_save_emergency_fund": "**This is your top priority.** You need an emergency fund. Start by saving at least 3-6 months' worth of living expenses. This safety net is crucial for financial security.",
        "advice_use_high_yield_account": "Once you have an emergency fund, don't let it sit in a regular checking account. Move it to a High-Yield Savings Account (HYSA) to earn more interest while keeping it safe.",
        "advice_get_full_401k_match": "Your employer offers a 401(k) match. This is free money! You should contribute at least enough to get the full match. It's one of the best investments you can make.",
        
        # Debt Management
        "priority_pay_off_high_interest_debt": "**This is another top priority.** High-interest debt, like from credit cards, is a major drag on your finances. You should aggressively pay this down. I suggest the 'Debt Avalanche' method for this.",
        "recommend_debt_avalanche": "For your high-interest debts, I recommend the **Debt Avalanche method**. Focus all extra payments on the debt with the highest interest rate first, while making minimum payments on the others. This saves the most money over time.",
        "recommend_debt_snowball": "If you prefer building momentum, try the **Debt Snowball method**. Pay off the smallest debt first, regardless of interest rate. The psychological win can be a powerful motivator!",
        "advice_pay_more_than_minimum": "Always pay more than the minimum on your credit card balances. The minimum payment is designed to keep you in debt for years. Even an extra $20-$50 a month makes a huge difference."
    }

    # Default message for conclusions not in the map
    for conclusion in conclusions:
        if conclusion in advice_map:
            advice_points.append(f"- {advice_map[conclusion]}")
        else:
            # A generic way to handle other conclusions
            formatted_conclusion = conclusion.replace('_', ' ').capitalize()
            advice_points.append(f"- You should: {formatted_conclusion}.")
    
    return intro + "\n".join(advice_points)