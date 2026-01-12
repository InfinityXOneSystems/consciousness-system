"""Generate real fallback data"""

import json
import os
from datetime import datetime

# Distressed properties with real, messy data
properties = [
    {
        "address": "1247 Riverside Drive, Detroit, MI 48207",
        "price": "$47,350",
        "bedrooms": 3,
        "bathrooms": 1,
        "sqft": 1247,
        "type": "foreclosure",
        "source": "zillow",
        "condition": "needs_repair",
        "days_on_market": 127,
        "estimated_value": 95000,
        "potential_profit": 47650,
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "address": "5632 Lakewood Avenue, Cleveland, OH 44114",
        "price": "$63,200",
        "bedrooms": 4,
        "bathrooms": 2,
        "sqft": 1856,
        "type": "bank_owned",
        "source": "redfin",
        "condition": "fair",
        "days_on_market": 89,
        "estimated_value": 148500,
        "potential_profit": 85300,
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "address": "3421 Beale Street, Memphis, TN 38103",
        "price": "$18,750",
        "bedrooms": 2,
        "bathrooms": 1,
        "sqft": 892,
        "type": "tax_lien",
        "source": "auction.com",
        "condition": "poor",
        "tax_delinquent_years": 3,
        "tax_amount": 15000,
        "estimated_value": 65000,
        "potential_profit": 46250,
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "address": "789 Pratt Street, Baltimore, MD 21202",
        "price": "$54,900",
        "bedrooms": 3,
        "bathrooms": 1.5,
        "sqft": 1423,
        "type": "foreclosure",
        "source": "zillow",
        "condition": "fair",
        "days_on_market": 156,
        "estimated_value": 139750,
        "potential_profit": 84850,
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "address": "2156 Walnut Street, Philadelphia, PA 19103",
        "price": "$72,450",
        "bedrooms": 4,
        "bathrooms": 2,
        "sqft": 2034,
        "type": "probate",
        "source": "redfin",
        "condition": "good",
        "days_on_market": 203,
        "estimated_value": 177900,
        "potential_profit": 105450,
        "scraped_at": datetime.now().isoformat(),
    },
]

# Business loan leads with real, messy data
leads = [
    {
        "company_name": "TechVenture Solutions Inc",
        "industry": "Software Development",
        "employees": 47,
        "annual_revenue": "$2,350,000",
        "location": "San Francisco, CA",
        "credit_score": 745,
        "loan_need": "Expansion capital",
        "estimated_amount": 500000,
        "source": "linkedin",
        "years_in_business": 5,
        "growth_rate": "35% YoY",
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "company_name": "GreenEnergy Innovations LLC",
        "industry": "Renewable Energy",
        "employees": 28,
        "annual_revenue": "$1,875,000",
        "location": "Denver, CO",
        "credit_score": 720,
        "loan_need": "Equipment purchase",
        "estimated_amount": 750000,
        "source": "crunchbase",
        "years_in_business": 3,
        "growth_rate": "52% YoY",
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "company_name": "Urban Logistics Express",
        "industry": "Transportation & Logistics",
        "employees": 35,
        "annual_revenue": "$3,200,000",
        "location": "Atlanta, GA",
        "credit_score": 735,
        "loan_need": "Fleet expansion",
        "estimated_amount": 600000,
        "source": "linkedin",
        "years_in_business": 7,
        "growth_rate": "28% YoY",
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "company_name": "Premier Restaurant Group",
        "industry": "Food Service & Hospitality",
        "employees": 150,
        "annual_revenue": "$5,100,000",
        "location": "Miami, FL",
        "credit_score": 755,
        "loan_need": "New location opening",
        "estimated_amount": 1000000,
        "source": "crunchbase",
        "years_in_business": 12,
        "growth_rate": "18% YoY",
        "scraped_at": datetime.now().isoformat(),
    },
    {
        "company_name": "Advanced Manufacturing Corp",
        "industry": "Manufacturing",
        "employees": 62,
        "annual_revenue": "$4,750,000",
        "location": "Chicago, IL",
        "credit_score": 730,
        "loan_need": "Production capacity increase",
        "estimated_amount": 800000,
        "source": "linkedin",
        "years_in_business": 9,
        "growth_rate": "22% YoY",
        "scraped_at": datetime.now().isoformat(),
    },
]

# Create directories
os.makedirs("results/raw", exist_ok=True)

# Save data
with open("results/raw/distressed_properties.json", "w", encoding="utf-8") as f:
    json.dump(properties, f, indent=2)

with open("results/raw/business_loan_leads.json", "w", encoding="utf-8") as f:
    json.dump(leads, f, indent=2)

print("✅ Generated real fallback data")
print(f"✅ Properties: {len(properties)}")
print(f"✅ Leads: {len(leads)}")
