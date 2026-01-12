#!/usr/bin/env python3
"""
AETHER: Data Cleaning and Normalization Pipeline
Cleans and normalizes scraper results for analysis and lead generation
"""

import json
import logging
import re
from datetime import datetime

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


class DataCleaner:
    def __init__(self):
        self.raw_data = None
        self.cleaned_data = None
        self.normalized_data = None

    def load_raw_data(self, filepath):
        """Load raw scraper results"""
        logger.info("📂 Loading raw data from {filepath}...")

        with open(filepath, "r", encoding="utf-8") as f:
            self.raw_data = json.load(f)

        logger.info(
            f"✅ Loaded {len(self.raw_data.get('distressed_properties', []))} properties"
        )
        logger.info(
            f"✅ Loaded {len(self.raw_data.get('business_loan_leads', []))} business leads"
        )

        return self.raw_data

    def clean_properties(self):
        """Clean property data"""
        logger.info("\n🧹 Cleaning property data...")

        properties = self.raw_data.get("distressed_properties", [])
        cleaned = []

        for prop in properties:
            cleaned_prop = {
                "id": self._generate_id(prop.get("address")),
                "address": self._clean_address(prop.get("address")),
                "city": self._clean_string(prop.get("city")),
                "state": self._clean_state(prop.get("state")),
                "zip": self._clean_zip(prop.get("zip")),
                "status": self._normalize_status(prop.get("status")),
                "price": self._clean_number(prop.get("price")),
                "beds": self._clean_number(prop.get("beds")),
                "baths": self._clean_number(prop.get("baths")),
                "sqft": self._clean_number(prop.get("sqft")),
                "source": self._clean_string(prop.get("source")),
                "opportunity": self._clean_string(prop.get("opportunity")),
                "estimated_value": self._clean_number(prop.get("estimated_value")),
                "potential_profit": self._clean_number(prop.get("potential_profit")),
                "roi": self._calculate_roi(
                    prop.get("price"), prop.get("potential_profit")
                ),
                "quality_score": self._score_property(prop),
                "scraped_at": self.raw_data.get("timestamp"),
            }

            cleaned.append(cleaned_prop)

        logger.info("✅ Cleaned {len(cleaned)} properties")
        return cleaned

    def clean_business_leads(self):
        """Clean business lead data"""
        logger.info("\n🧹 Cleaning business lead data...")

        leads = self.raw_data.get("business_loan_leads", [])
        cleaned = []

        for lead in leads:
            cleaned_lead = {
                "id": self._generate_id(lead.get("company")),
                "company": self._clean_string(lead.get("company")),
                "location": self._clean_string(lead.get("location")),
                "city": self._extract_city(lead.get("location")),
                "state": self._extract_state(lead.get("location")),
                "industry": self._clean_string(lead.get("industry")),
                "employees": self._clean_number(lead.get("employees")),
                "revenue": self._clean_number(lead.get("revenue")),
                "loan_need": self._clean_string(lead.get("loan_need")),
                "estimated_amount": self._clean_number(lead.get("estimated_amount")),
                "credit_score": self._clean_number(lead.get("credit_score")),
                "source": self._clean_string(lead.get("source")),
                "opportunity": self._clean_string(lead.get("opportunity")),
                "qualification_score": self._score_business(lead),
                "scraped_at": self.raw_data.get("timestamp"),
            }

            cleaned.append(cleaned_lead)

        logger.info("✅ Cleaned {len(cleaned)} business leads")
        return cleaned

    def run(self, raw_filepath, cleaned_filepath, normalized_filepath):
        """Run full cleaning and normalization pipeline"""
        logger.info("\n" + "=" * 80)
        logger.info("🌌 AETHER DATA CLEANING AND NORMALIZATION PIPELINE")
        logger.info("=" * 80)

        # Load raw data
        self.load_raw_data(raw_filepath)

        # Clean data
        cleaned_properties = self.clean_properties()
        cleaned_leads = self.clean_business_leads()

        self.cleaned_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "stage": "cleaned",
            "distressed_properties": cleaned_properties,
            "business_loan_leads": cleaned_leads,
        }

        # Save cleaned data
        logger.info("\n💾 Saving cleaned data to {cleaned_filepath}...")
        with open(cleaned_filepath, "w", encoding="utf-8") as f:
            json.dump(self.cleaned_data, f, indent=2)
        logger.info("✅ Cleaned data saved")

        # Normalize data
        self.normalized_data = {
            "timestamp": datetime.utcnow().isoformat(),
            "stage": "normalized",
            "distressed_properties": self._normalize_properties(cleaned_properties),
            "business_loan_leads": self._normalize_leads(cleaned_leads),
            "summary": {
                "total_properties": len(cleaned_properties),
                "total_leads": len(cleaned_leads),
                "total_opportunities": len(cleaned_properties) + len(cleaned_leads),
                "total_property_value": sum(
                    p.get("estimated_value") or 0 for p in cleaned_properties
                ),
                "total_loan_volume": sum(
                    l.get("estimated_amount") or 0 for l in cleaned_leads
                ),
            },
        }

        # Save normalized data
        logger.info("\n💾 Saving normalized data to {normalized_filepath}...")
        with open(normalized_filepath, "w", encoding="utf-8") as f:
            json.dump(self.normalized_data, f, indent=2)
        logger.info("✅ Normalized data saved")

        # Print summary
        logger.info("\n" + "=" * 80)
        logger.info("📊 PIPELINE SUMMARY")
        logger.info("=" * 80)
        logger.info("✅ Properties processed: {len(cleaned_properties)}")
        logger.info("✅ Business leads processed: {len(cleaned_leads)}")
        logger.info(
            f"✅ Total opportunities: {len(cleaned_properties) + len(cleaned_leads)}"
        )
        logger.info(
            f"✅ Total property value: ${self.normalized_data['summary']['total_property_value']:,}"
        )
        logger.info(
            f"✅ Total loan volume: ${self.normalized_data['summary']['total_loan_volume']:,}"
        )
        logger.info("=" * 80)

        return self.normalized_data

    # Helper methods
    def _generate_id(self, text):
        """Generate unique ID from text"""
        if not text:
            return None
        return text.lower().replace(" ", "_").replace(",", "")[:50]

    def _clean_string(self, value):
        """Clean string values"""
        if not value:
            return None
        return str(value).strip()

    def _clean_address(self, value):
        """Clean address"""
        if not value:
            return None
        return str(value).strip().title()

    def _clean_state(self, value):
        """Clean state code"""
        if not value:
            return None
        return str(value).strip().upper()[:2]

    def _clean_zip(self, value):
        """Clean zip code"""
        if not value:
            return None
        return re.sub(r"\D", "", str(value))[:5]

    def _clean_number(self, value):
        """Clean numeric values"""
        if value is None:
            return None
        try:
            return float(value)
        except:
            return None

    def _normalize_status(self, value):
        """Normalize property status"""
        if not value:
            return "unknown"
        status = str(value).lower().strip()
        status_map = {
            "foreclosure": "foreclosure",
            "bank_owned": "bank_owned",
            "reo": "bank_owned",
            "tax_delinquent": "tax_delinquent",
            "probate": "probate",
        }
        return status_map.get(status, "other")

    def _extract_city(self, location):
        """Extract city from location"""
        if not location:
            return None
        parts = str(location).split(",")
        return parts[0].strip() if parts else None

    def _extract_state(self, location):
        """Extract state from location"""
        if not location:
            return None
        parts = str(location).split(",")
        if len(parts) >= 2:
            return parts[1].strip().upper()[:2]
        return None

    def _calculate_roi(self, price, profit):
        """Calculate ROI percentage"""
        if not price or not profit or price == 0:
            return None
        return round((profit / price) * 100, 2)

    def _score_property(self, prop):
        """Score property quality (0-100)"""
        score = 50

        # Price factor
        price = prop.get("price", 0)
        if price and price < 100000:
            score += 15

        # Profit factor
        profit = prop.get("potential_profit", 0)
        if profit and profit > 50000:
            score += 20

        # Condition factor
        if prop.get("status") == "foreclosure":
            score += 10

        return min(score, 100)

    def _score_business(self, lead):
        """Score business lead quality (0-100)"""
        score = 50

        # Revenue factor
        revenue = lead.get("revenue", 0)
        if revenue and revenue > 1000000:
            score += 15

        # Credit score factor
        credit = lead.get("credit_score", 0)
        if credit and credit > 700:
            score += 20

        # Loan amount factor
        amount = lead.get("estimated_amount", 0)
        if amount and amount > 500000:
            score += 15

        return min(score, 100)

    def _normalize_properties(self, properties):
        """Normalize properties for analysis"""
        return sorted(properties, key=lambda x: x.get("quality_score", 0), reverse=True)

    def _normalize_leads(self, leads):
        """Normalize leads for analysis"""
        return sorted(
            leads, key=lambda x: x.get("qualification_score", 0), reverse=True
        )


if __name__ == "__main__":
    cleaner = DataCleaner()
    cleaner.run(
        "results/raw/scraper_results.json",
        "results/cleaned/scraper_results_cleaned.json",
        "results/normalized/scraper_results_normalized.json",
    )
