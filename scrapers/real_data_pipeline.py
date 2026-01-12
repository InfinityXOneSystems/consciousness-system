"""
REAL DATA PIPELINE
Uses actual APIs and public datasets to get real business and property data
"""

import json
import sys
from datetime import datetime

sys.path.append("/opt/.manus/.sandbox-runtime")


class RealDataPipeline:
    def __init__(self):
        self.properties = []
        self.leads = []
        self.errors = []

    def get_company_data_from_linkedin(self, company_names):
        """Get real company data from LinkedIn API"""
        print("🔗 Fetching company data from LinkedIn...")

        try:
            from data_api import ApiClient

            client = ApiClient()

            for company in company_names:
                try:
                    print(f"  Fetching: {company}")
                    response = client.call_api(
                        "LinkedIn/get_company_details", query={"username": company}
                    )

                    if response and response.get("success"):
                        data = response.get("data", {})

                        lead = {
                            "company_name": data.get("name", company),
                            "industry": ", ".join(data.get("industries", [])),
                            "employees": data.get("staffCount", "N/A"),
                            "website": data.get("website", "N/A"),
                            "phone": data.get("phone", "N/A"),
                            "linkedin_url": data.get("linkedinUrl", "N/A"),
                            "crunchbase_url": data.get("crunchbaseUrl", "N/A"),
                            "source": "linkedin",
                            "scraped_at": datetime.now().isoformat(),
                        }

                        self.leads.append(lead)
                        print(
                            f"    ✓ {data.get('name')} - {data.get('staffCount')} employees"
                        )

                except Exception as e:
                    print(f"    ✗ Error: {e}")
                    self.errors.append(
                        {"source": "linkedin", "company": company, "error": str(e)}
                    )

        except Exception as e:
            print(f"  Error initializing LinkedIn API: {e}")
            self.errors.append({"source": "linkedin", "error": str(e)})

    def get_stock_data(self, symbols):
        """Get real company data from stock market API"""
        print("📈 Fetching company data from stock market...")

        try:
            from data_api import ApiClient

            client = ApiClient()

            for symbol in symbols:
                try:
                    print(f"  Fetching: {symbol}")
                    response = client.call_api(
                        "YahooFinance/get_stock_profile", query={"symbol": symbol}
                    )

                    if response:
                        quote_type = response.get("quoteType", {})
                        asset_profile = response.get("assetProfile", {})
                        price = response.get("price", {})

                        lead = {
                            "company_name": quote_type.get("longName", symbol),
                            "symbol": symbol,
                            "industry": asset_profile.get("industry", "N/A"),
                            "sector": asset_profile.get("sector", "N/A"),
                            "employees": asset_profile.get("fullTimeEmployees", "N/A"),
                            "website": asset_profile.get("website", "N/A"),
                            "market_cap": price.get("marketCap", {}).get("fmt", "N/A"),
                            "source": "yahoo_finance",
                            "scraped_at": datetime.now().isoformat(),
                        }

                        self.leads.append(lead)
                        print(
                            f"    ✓ {quote_type.get('longName')} - {asset_profile.get('industry')}"
                        )

                except Exception as e:
                    print(f"    ✗ Error: {e}")
                    self.errors.append(
                        {"source": "yahoo_finance", "symbol": symbol, "error": str(e)}
                    )

        except Exception as e:
            print(f"  Error initializing stock API: {e}")
            self.errors.append({"source": "yahoo_finance", "error": str(e)})

    def run(self):
        """Run the data pipeline"""
        print("🌌 STARTING REAL DATA PIPELINE")
        print("=" * 70)

        # Get company data from LinkedIn
        companies = ["microsoft", "apple", "tesla", "amazon", "google"]
        self.get_company_data_from_linkedin(companies)

        # Get stock data
        stocks = ["AAPL", "MSFT", "TSLA", "AMZN", "GOOGL"]
        self.get_stock_data(stocks)

        # Save results
        import os

        os.makedirs("results/raw", exist_ok=True)

        with open("results/raw/real_leads.json", "w", encoding="utf-8") as f:
            json.dump(self.leads, f, indent=2)

        with open("results/raw/pipeline_errors.json", "w", encoding="utf-8") as f:
            json.dump(self.errors, f, indent=2)

        print("\n" + "=" * 70)
        print(f"✅ Leads found: {len(self.leads)}")
        print(f"⚠️  Errors: {len(self.errors)}")
        print("=" * 70)

        return {"leads": self.leads, "errors": self.errors}


def main():
    pipeline = RealDataPipeline()
    results = pipeline.run()

    print("\n📊 RESULTS:")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
