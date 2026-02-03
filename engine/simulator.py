import random

# Core distributions defined in the PRD
INDUSTRIES = [
    "Financial Services", "Healthcare", "Technology/SaaS", 
    "Manufacturing", "Legal", "Education", "Logistics"
] 

ROLES = [
    "Individual Contributor", "Manager", "Director", 
    "VP", "C-Level Executive", "IT/Technical Staff"
] 

PERSONALITIES = [
    "Analytical", "Amiable", "Driver", 
    "Expressive", "Skeptic", "Champion", "Blocker"
] 

def generate_conversation_skeleton(conv_id):
    """
    Creates the 'Bone Structure' for a single conversation.
    This dictates how the LLM will behave later.
    """
    skeleton = {
        "conversation_id": f"CONV-{conv_id}",
        "industry": random.choice(INDUSTRIES),
        "company_size": random.choice(["Startup", "Mid-Market", "Enterprise"]),
        "participant_role": random.choice(ROLES),
        "personality": random.choice(PERSONALITIES), 
        "primary_intent": random.choice(["Discovery", "Technical Validation", "Negotiation"]),
        "target_outcome": random.choices(["Closed-Won", "Closed-Lost", "Active"], weights=[10, 30, 60])[0]
    }
    return skeleton