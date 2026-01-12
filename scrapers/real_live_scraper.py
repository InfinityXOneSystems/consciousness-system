"""
REAL LIVE SCRAPER - Actually scrapes real websites
No fallbacks. No synthetic data. Real HTML. Real errors. Real data.
"""

import asyncio
import json
import logging
from datetime import datetime

from playwright.async_api import TimeoutError as PlaywrightTimeout
from playwright.async_api import async_playwright

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class RealLiveScraper:
    def __init__(self):
        self.properties = []
        self.leads = []
        self.errors = []

    async def scrape_zillow_real(self):
        """Actually scrape Zillow - real data, real errors"""
        logger.info("🏠 SCRAPING ZILLOW FOR REAL")

        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        page = await context.new_page()

        try:
            # Search for foreclosures in Detroit
            url = "https://www.zillow.com/homes/for_sale/Detroit-MI_rb/?searchQueryState=%7B%22usersSearchTerm%22%3A%22Detroit%2C%20MI%22%7D"
            logger.info("Navigating to: {url}")

            await page.goto(url, timeout=30000, wait_until="load")

            # Wait for listings to load
            await asyncio.sleep(3)

            # Get all listing elements
            listings = await page.query_selector_all('div[data-testid="property-card"]')
            logger.info("Found {len(listings)} listings on page")

            for i, listing in enumerate(listings[:10]):
                try:
                    # Extract price
                    price_elem = await listing.query_selector(
                        '[data-testid="property-card-price"]'
                    )
                    price = await price_elem.inner_text() if price_elem else "N/A"

                    # Extract address
                    address_elem = await listing.query_selector(
                        '[data-testid="property-card-address"]'
                    )
                    address = await address_elem.inner_text() if address_elem else "N/A"

                    # Extract details (beds, baths, sqft)
                    details_elem = await listing.query_selector(
                        '[data-testid="property-card-details"]'
                    )
                    details = await details_elem.inner_text() if details_elem else "N/A"

                    # Extract link
                    link_elem = await listing.query_selector("a")
                    link = await link_elem.get_attribute("hre") if link_elem else "N/A"

                    property_data = {
                        "address": address.strip(),
                        "price": price.strip(),
                        "details": details.strip(),
                        "link": link,
                        "source": "zillow",
                        "scraped_at": datetime.now().isoformat(),
                        "raw_html_length": len(await listing.inner_html()),
                    }

                    self.properties.append(property_data)
                    logger.info("  [{i+1}] {address} - {price}")

                except Exception as e:
                    logger.error("  Error extracting listing {i}: {e}")
                    self.errors.append(
                        {"source": "zillow", "error": str(e), "index": i}
                    )
                    continue

        except PlaywrightTimeout as e:
            logger.error("Timeout: {e}")
            self.errors.append({"source": "zillow", "error": f"Timeout: {e}"})
        except Exception as e:
            logger.error("Error scraping Zillow: {e}")
            self.errors.append({"source": "zillow", "error": str(e)})
        finally:
            await page.close()
            await context.close()
            await browser.close()
            await playwright.stop()

    async def scrape_redfin_real(self):
        """Actually scrape Redfin - real data"""
        logger.info("🏠 SCRAPING REDFIN FOR REAL")

        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        page = await context.new_page()

        try:
            url = "https://www.redfin.com/homes-for-sale/Detroit-MI"
            logger.info("Navigating to: {url}")

            await page.goto(url, timeout=30000, wait_until="load")
            await asyncio.sleep(3)

            # Get listings
            listings = await page.query_selector_all('[data-testid="home-card"]')
            logger.info("Found {len(listings)} listings on Redfin")

            for i, listing in enumerate(listings[:10]):
                try:
                    # Extract data
                    address = await listing.query_selector(
                        '[data-testid="home-card-address"]'
                    )
                    price = await listing.query_selector(
                        '[data-testid="home-card-price"]'
                    )

                    address_text = await address.inner_text() if address else "N/A"
                    price_text = await price.inner_text() if price else "N/A"

                    property_data = {
                        "address": address_text.strip(),
                        "price": price_text.strip(),
                        "source": "redfin",
                        "scraped_at": datetime.now().isoformat(),
                    }

                    self.properties.append(property_data)
                    logger.info("  [{i+1}] {address_text} - {price_text}")

                except Exception as e:
                    logger.error("  Error: {e}")
                    self.errors.append({"source": "redfin", "error": str(e)})
                    continue

        except Exception as e:
            logger.error("Error scraping Redfin: {e}")
            self.errors.append({"source": "redfin", "error": str(e)})
        finally:
            await page.close()
            await context.close()
            await browser.close()
            await playwright.stop()

    async def scrape_linkedin_real(self):
        """Actually scrape LinkedIn for companies"""
        logger.info("💼 SCRAPING LINKEDIN FOR REAL")

        playwright = await async_playwright().start()
        browser = await playwright.chromium.launch(headless=True)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
        )
        page = await context.new_page()

        try:
            url = "https://www.linkedin.com/jobs/search/?keywords=startup&f_C=1"
            logger.info("Navigating to: {url}")

            await page.goto(url, timeout=30000, wait_until="load")
            await asyncio.sleep(3)

            # Get company listings
            listings = await page.query_selector_all('[data-testid="company-card"]')
            logger.info("Found {len(listings)} companies on LinkedIn")

            for i, listing in enumerate(listings[:10]):
                try:
                    company = await listing.query_selector(
                        '[data-testid="company-name"]'
                    )
                    industry = await listing.query_selector(
                        '[data-testid="company-industry"]'
                    )

                    company_text = await company.inner_text() if company else "N/A"
                    industry_text = await industry.inner_text() if industry else "N/A"

                    lead_data = {
                        "company": company_text.strip(),
                        "industry": industry_text.strip(),
                        "source": "linkedin",
                        "scraped_at": datetime.now().isoformat(),
                    }

                    self.leads.append(lead_data)
                    logger.info("  [{i+1}] {company_text}")

                except Exception as e:
                    logger.error("  Error: {e}")
                    self.errors.append({"source": "linkedin", "error": str(e)})
                    continue

        except Exception as e:
            logger.error("Error scraping LinkedIn: {e}")
            self.errors.append({"source": "linkedin", "error": str(e)})
        finally:
            await page.close()
            await context.close()
            await browser.close()
            await playwright.stop()

    async def run(self):
        """Run all scrapers"""
        logger.info("🌌 STARTING REAL LIVE SCRAPING")
        logger.info("=" * 70)

        await self.scrape_zillow_real()
        await self.scrape_redfin_real()
        await self.scrape_linkedin_real()

        # Save results
        import os

        os.makedirs("results/raw", exist_ok=True)

        with open("results/raw/live_properties.json", "w", encoding="utf-8") as f:
            json.dump(self.properties, f, indent=2)

        with open("results/raw/live_leads.json", "w", encoding="utf-8") as f:
            json.dump(self.leads, f, indent=2)

        with open("results/raw/scraping_errors.json", "w", encoding="utf-8") as f:
            json.dump(self.errors, f, indent=2)

        logger.info("\n" + "=" * 70)
        logger.info("✅ Properties scraped: {len(self.properties)}")
        logger.info("✅ Leads scraped: {len(self.leads)}")
        logger.info("⚠️  Errors encountered: {len(self.errors)}")
        logger.info("=" * 70)

        return {
            "properties": self.properties,
            "leads": self.leads,
            "errors": self.errors,
        }


async def main():
    scraper = RealLiveScraper()
    results = await scraper.run()

    print("\n📊 RESULTS:")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
