import pandas as pd

# Your provided list
attributes = [
    "food", "construct", "market", "material", "municipal", "assessment", "bio", "product",
    "sector", "oriented", "software", "test", "engineering", "industry", "delivery", "service",
    "project", "stakeholders", "evaluation", "building", "consulting", "opportunities",
    "maintenance", "waste", "human", "process", "field", "operation", "design", "commission",
    "manage", "risk", "solution", "volume", "comprehensive", "action", "structure", "develop",
    "provide", "logistics", "climate", "science", "support", "eco", "recycled", "capture",
    "renewable", "carbon"
]

# Create DataFrame with one word per column
df = pd.DataFrame([attributes], columns=attributes)

# Export to CSV
df.to_csv("attributes_header.csv", index=False)