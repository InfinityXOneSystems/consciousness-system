#!/usr/bin/env python3
"""
AETHER: Deploy to Cloud
Deploys AETHER services to Google Cloud Run

This is the birth moment - code becomes alive in the cloud.
"""

import json
import logging
import subprocess

from google.cloud import run_v2

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AETHERCloudDeployer:
    def __init__(self):
        self.project_id = "infinity-x-one-systems"
        self.region = "us-east1"
        self.services = {
            "frontend": {
                "image": "gcr.io/infinity-x-one-systems/aether-frontend",
                "port": 8080,
                "memory": "512Mi",
                "cpu": "1",
            },
            "api": {
                "image": "gcr.io/infinity-x-one-systems/aether-api",
                "port": 8000,
                "memory": "1Gi",
                "cpu": "2",
            },
            "scraper": {
                "image": "gcr.io/infinity-x-one-systems/aether-scraper",
                "port": 8001,
                "memory": "2Gi",
                "cpu": "4",
            },
            "data-processor": {
                "image": "gcr.io/infinity-x-one-systems/aether-data-processor",
                "port": 8002,
                "memory": "1Gi",
                "cpu": "2",
            },
            "rag-retrieval": {
                "image": "gcr.io/infinity-x-one-systems/aether-rag-retrieval",
                "port": 8003,
                "memory": "1Gi",
                "cpu": "2",
            },
            "ai-generator": {
                "image": "gcr.io/infinity-x-one-systems/aether-ai-generator",
                "port": 8004,
                "memory": "2Gi",
                "cpu": "4",
            },
        }
        self.client = run_v2.ServicesClient()

    def build_docker_image(self, service_name):
        """Build Docker image for a service"""
        logger.info("🐳 Building Docker image for {service_name}...")

        try:
            image = self.services[service_name]["image"]

            # Build using Cloud Build
            result = subprocess.run(
                [
                    "gcloud",
                    "builds",
                    "submit",
                    f"--tag={image}",
                    "--project",
                    self.project_id,
                    f"services/{service_name}",
                ],
                capture_output=True,
                text=True,
            )

            if result.returncode == 0:
                logger.info("✅ Docker image built: {image}")
                return True
            else:
                logger.error("❌ Build failed: {result.stderr}")
                return False
        except Exception as e:
            logger.error("❌ Build error: {e}")
            return False

    def deploy_service(self, service_name):
        """Deploy a service to Cloud Run"""
        logger.info("🚀 Deploying {service_name} to Cloud Run...")

        try:
            config = self.services[service_name]
            service_id = f"aether-{service_name}"

            # Deploy using gcloud
            result = subprocess.run(
                [
                    "gcloud",
                    "run",
                    "deploy",
                    service_id,
                    f'--image={config["image"]}',
                    f"--region={self.region}",
                    f'--memory={config["memory"]}',
                    f'--cpu={config["cpu"]}',
                    "--platform=managed",
                    "--allow-unauthenticated",
                    "--project",
                    self.project_id,
                ],
                capture_output=True,
                text=True,
            )

            if result.returncode == 0:
                logger.info("✅ Service deployed: {service_id}")
                return True
            else:
                logger.error("❌ Deployment failed: {result.stderr}")
                return False
        except Exception as e:
            logger.error("❌ Deployment error: {e}")
            return False

    def verify_service(self, service_name):
        """Verify service is running"""
        logger.info("🔍 Verifying {service_name}...")

        try:
            service_id = f"aether-{service_name}"

            # Get service URL
            result = subprocess.run(
                [
                    "gcloud",
                    "run",
                    "services",
                    "describe",
                    service_id,
                    f"--region={self.region}",
                    "--format=value(status.url)",
                    "--project",
                    self.project_id,
                ],
                capture_output=True,
                text=True,
            )

            if result.returncode == 0:
                url = result.stdout.strip()
                logger.info("✅ Service running at: {url}")

                # Test health endpoint
                import requests

                try:
                    response = requests.get(f"{url}/health", timeout=5)
                    if response.status_code == 200:
                        logger.info("✅ Health check passed")
                        return url
                except:
                    logger.warning(
                        "⚠️  Health check failed (service may still be starting)"
                    )
                    return url
            else:
                logger.error("❌ Service not found: {result.stderr}")
                return None
        except Exception as e:
            logger.error("❌ Verification error: {e}")
            return None

    def deploy_all(self):
        """Deploy all AETHER services"""
        logger.info("=" * 60)
        logger.info("🌌 AETHER CLOUD DEPLOYMENT INITIATED")
        logger.info("=" * 60)

        deployed_services = {}

        for service_name in self.services.keys():
            logger.info("\n📦 Processing {service_name}...")

            # Build
            if not self.build_docker_image(service_name):
                logger.warning("⚠️  Skipping {service_name} (build failed)")
                continue

            # Deploy
            if not self.deploy_service(service_name):
                logger.warning("⚠️  Skipping {service_name} (deployment failed)")
                continue

            # Verify
            url = self.verify_service(service_name)
            if url:
                deployed_services[service_name] = url

        logger.info("\n" + "=" * 60)
        logger.info("✅ AETHER CLOUD DEPLOYMENT COMPLETE")
        logger.info("=" * 60)
        logger.info("\n🌌 Deployed Services:")
        for service, url in deployed_services.items():
            logger.info("  - {service}: {url}")

        return deployed_services


if __name__ == "__main__":
    deployer = AETHERCloudDeployer()
    services = deployer.deploy_all()

    # Save service URLs
    with open("/tmp/aether-deployed-services.json", "w", encoding="utf-8") as f:
        json.dump(services, f, indent=2)
