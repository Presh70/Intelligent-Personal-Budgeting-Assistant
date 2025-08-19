# expert_system.py

# --- KNOWLEDGE BASE: 50 RULES FOR PERSONAL BUDGETING ---
# The rules are structured as a list of dictionaries.
# 'if': A list of conditions that must all be true in the 'facts' for the rule to fire.
# 'then': A list of new facts or conclusions to add if the rule fires.

def get_knowledge_base():
    """Returns the list of 50 financial rules."""
    rules = [
        # --- I. Foundational Budgeting Rules (1-10) ---
        {'if': ['has_income'], 'then': ['calculate_net_income']},
        {'if': ['has_net_income'], 'then': ['establish_budget']},
        {'if': ['establishing_budget'], 'then': ['track_income_and_expenses']},
        {'if': ['tracking_for_first_time'], 'then': ['advice_track_for_one_month']},
        {'if': ['income > expenses'], 'then': ['allocate_surplus']},
        {'if': ['expenses > income'], 'then': ['advice_reduce_spending']},
        {'if': ['new_to_budgeting'], 'then': ['recommend_50_30_20_rule']},
        {'if': ['high_living_costs', '50_30_20_unsuitable'], 'then': ['recommend_60_20_20_rule']},
        {'if': ['prefers_hands_on_approach'], 'then': ['recommend_envelope_system']},
        {'if': ['wants_all_dollars_allocated'], 'then': ['recommend_zero_based_budgeting']},

        # --- II. Expense Management Rules (11-20) ---
        {'if': ['high_non_essential_spending'], 'then': ['advice_no_spend_challenge']},
        {'if': ['frequent_dining_out'], 'then': ['advice_meal_prep']},
        {'if': ['high_subscription_costs'], 'then': ['advice_review_subscriptions']},
        {'if': ['considering_impulse_buy'], 'then': ['advice_30_day_rule']},
        {'if': ['considering_large_purchase'], 'then': ['advice_price_tag_rule']},
        {'if': ['high_utility_bills'], 'then': ['advice_energy_saving']},
        {'if': ['high_transport_costs'], 'then': ['advice_alternative_transport']},
        {'if': ['high_grocery_bills'], 'then': ['advice_use_shopping_list']},
        {'if': ['has_misc_spending_category'], 'then': ['advice_analyze_misc_spending']},
        {'if': ['overspends_in_category'], 'then': ['advice_set_strict_limit']},

        # --- III. Savings and Investment Rules (21-30) ---
        {'if': ['no_emergency_fund'], 'then': ['priority_save_emergency_fund']},
        {'if': ['has_emergency_fund'], 'then': ['advice_use_high_yield_account']},
        {'if': ['receives_paycheck'], 'then': ['advice_pay_yourself_first']},
        {'if': ['has_employer_401k_match'], 'then': ['advice_get_full_401k_match']},
        {'if': ['has_surplus_savings'], 'then': ['advice_invest_for_long_term']},
        {'if': ['new_to_investing'], 'then': ['recommend_index_funds_etfs']},
        {'if': ['is_young_investor'], 'then': ['advice_higher_stock_allocation']},
        {'if': ['near_retirement'], 'then': ['advice_higher_bond_allocation']},
        {'if': ['wants_to_estimate_growth'], 'then': ['advice_use_rule_of_72']},
        {'if': ['considering_investment'], 'then': ['advice_understand_risks_fees']},

        # --- IV. Debt Management Rules (31-40) ---
        {'if': ['has_high_interest_debt'], 'then': ['priority_pay_off_high_interest_debt']},
        {'if': ['has_multiple_debts', 'prefers_motivation'], 'then': ['recommend_debt_snowball']},
        {'if': ['has_multiple_debts', 'prefers_efficiency'], 'then': ['recommend_debt_avalanche']},
        {'if': ['has_credit_card_debt'], 'then': ['advice_pay_more_than_minimum']},
        {'if': ['struggling_with_debt'], 'then': ['advice_create_repayment_plan']},
        {'if': ['has_good_credit_score', 'has_debt'], 'then': ['advice_explore_debt_consolidation']},
        {'if': ['considering_new_debt'], 'then': ['advice_check_dti_ratio']},
        {'if': ['has_fixed_rate_loan'], 'then': ['info_fixed_rate_payment']},
        {'if': ['has_variable_rate_loan'], 'then': ['info_variable_rate_payment']},
        {'if': ['has_student_loans'], 'then': ['advice_investigate_repayment_plans']},

        # --- V. Financial Goals and Mindset Rules (41-50) ---
        {'if': ['no_clear_financial_goals'], 'then': ['advice_set_financial_goals']},
        {'if': ['has_financial_goal'], 'then': ['advice_break_down_goals']},
        {'if': ['has_goal_with_deadline'], 'then': ['advice_calculate_monthly_savings_for_goal']},
        {'if': ['achieves_milestone'], 'then': ['advice_celebrate_milestones']},
        {'if': ['income_increased'], 'then': ['advice_avoid_lifestyle_inflation']},
        {'if': ['has_financial_setback'], 'then': ['advice_review_and_adjust_budget']},
        {'if': ['in_a_partnership'], 'then': ['advice_regular_budget_meetings']},
        {'if': ['feels_overwhelmed'], 'then': ['advice_be_patient_with_yourself']},
        {'if': ['reviews_budget_regularly'], 'then': ['info_more_likely_to_succeed']},
        {'if': ['has_dependents'], 'then': ['advice_consider_insurance']},
    ]
    return rules

# --- INFERENCE ENGINE: FORWARD CHAINING ---

def forward_chaining(rules, initial_facts):
    """
    Applies forward chaining to a set of rules and initial facts.
    Returns a list of all derived conclusions.
    """
    facts = set(initial_facts)
    conclusions = set()
    
    # Loop until no new facts can be added
    while True:
        new_facts_added = False
        for rule in rules:
            # Check if all conditions of the rule are met by the current facts
            conditions_met = all(condition in facts for condition in rule['if'])
            
            # Check if the conclusion is not already a fact
            conclusion_is_new = any(conclusion not in facts for conclusion in rule['then'])

            if conditions_met and conclusion_is_new:
                for conclusion in rule['then']:
                    if conclusion not in facts:
                        facts.add(conclusion)
                        conclusions.add(conclusion)
                        new_facts_added = True
        
        if not new_facts_added:
            break
            
    return sorted(list(conclusions))