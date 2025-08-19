# app.py

import streamlit as st
from expert_system import get_knowledge_base, forward_chaining
from generative_ai_simulation import format_advice

# --- STREAMLIT PAGE CONFIG ---
st.set_page_config(page_title="Intelligent Budgeting System", layout="wide")

# --- UI LAYOUT ---
st.title("🤖 Intelligent Personal Budgeting Assistant")
st.markdown("This system uses a rule-based expert system and a simulated Generative AI to give you personalized financial advice.")

# Use columns for a cleaner layout
col1, col2 = st.columns(2)

with col1:
    st.header("👤 Your Profile")
    user_name = st.text_input("What is your name?", "Alex")
    
    st.subheader("Monthly Finances ($)")
    income = st.number_input("Your total monthly after-tax income:", min_value=0, value=4000)
    expenses = st.number_input("Your total monthly expenses (rent, bills, etc.):", min_value=0, value=3500)
    
    st.subheader("Current Situation ($)")
    savings = st.number_input("How much do you have in savings?", min_value=0, value=1000)
    debt = st.number_input("How much high-interest debt (e.g., credit cards) do you have?", min_value=0, value=5000)

with col2:
    st.header("💡 Your Habits & Goals")
    
    new_to_budgeting = st.checkbox("I'm new to budgeting.")
    prefers_motivation = st.checkbox("I'm motivated by small wins when paying off debt.")
    has_employer_match = st.checkbox("My employer offers a 401(k) or retirement match.")
    has_dependents = st.checkbox("I have dependents (children, etc.).")
    
    # A slider for non-essential spending
    non_essential_spending = st.slider(
        "How would you rate your non-essential spending (dining out, shopping)?",
        min_value=1, max_value=10, value=7, 
        help="1 = Very low, 10 = Very high"
    )

# --- PROCESSING LOGIC ---
if st.button("✨ Get My Personalized Advice", use_container_width=True):
    # 1. Gather Initial Facts from User Input
    initial_facts = []
    
    if income > 0:
        initial_facts.append('has_income')
    if expenses > income:
        initial_facts.append('expenses > income')
    if income > expenses:
        initial_facts.append('income > expenses')
    
    # Check for emergency fund (simple check: less than 3x monthly expenses)
    if savings < (expenses * 3):
        initial_facts.append('no_emergency_fund')
    else:
        initial_facts.append('has_emergency_fund')
        initial_facts.append('has_surplus_savings') # Assume surplus if EF is full

    if debt > 0:
        initial_facts.append('has_high_interest_debt')
        initial_facts.append('has_credit_card_debt')
        initial_facts.append('has_multiple_debts') # Assumption for demo
    
    if new_to_budgeting:
        initial_facts.append('new_to_budgeting')
    
    if prefers_motivation:
        initial_facts.append('prefers_motivation')
    else:
        # Default to efficiency if motivation isn't prioritized
        initial_facts.append('prefers_efficiency')
        
    if has_employer_match:
        initial_facts.append('has_employer_401k_match')

    if has_dependents:
        initial_facts.append('has_dependents')

    if non_essential_spending > 6: # If spending is high
        initial_facts.append('high_non_essential_spending')
        initial_facts.append('frequent_dining_out') # Assumption for demo

    # 2. Run the Inference Engine
    st.info("Running the expert system to analyze your situation...")
    rules = get_knowledge_base()
    conclusions = forward_chaining(rules, initial_facts)

    # 3. Use the "Generative AI" to format the output
    st.success("Analysis complete! Here is your plan:")
    
    with st.expander("Show Raw Expert System Conclusions", expanded=False):
        st.write("These are the direct logical conclusions from the rule-based system:")
        st.code(conclusions if conclusions else "No specific conclusions were triggered.")
    
    # Display the final, user-friendly advice
    final_advice = format_advice(conclusions, user_name)
    st.markdown(final_advice)