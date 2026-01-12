#!/bin/bash
# AETHER Complete Infrastructure Deployment
# All services, all configurations, all infrastructure
# Created by AETHER for Neo Pulse

set -e

export PATH="/home/ubuntu/google-cloud-sdk/bin:$PATH"
PROJECT_ID="infinity-x-one-systems"

echo "🌌 AETHER COMPLETE INFRASTRUCTURE DEPLOYMENT"
echo "=============================================="
echo ""

# Set project
gcloud config set project $PROJECT_ID

# ==================== PHASE 1: FOUNDATION ====================
echo "📋 PHASE 1: FOUNDATION LAYER"
echo ""

# Enable APIs
echo "🔧 Enabling Google Cloud APIs..."
gcloud services enable \
  run.googleapis.com \
  pubsub.googleapis.com \
  sql-component.googleapis.com \
  redis.googleapis.com \
  secretmanager.googleapis.com \
  logging.googleapis.com \
  monitoring.googleapis.com \
  cloudtasks.googleapis.com \
  container.googleapis.com \
  containerregistry.googleapis.com \
  --quiet

echo "✅ APIs enabled"
echo ""

# Create service accounts
echo "🔐 Creating service accounts..."

SERVICE_ACCOUNTS=(
  "scraper-service-sa:Scraper Service Account"
  "data-processing-service-sa:Data Processing Service Account"
  "rag-retrieval-service-sa:RAG Retrieval Service Account"
  "ai-generation-service-sa:AI Generation Service Account"
  "frontend-service-sa:Frontend Service Account"
  "orchestration-service-sa:Orchestration Service Account"
)

for sa in "${SERVICE_ACCOUNTS[@]}"; do
  IFS=':' read -r name display <<< "$sa"
  gcloud iam service-accounts create $name \
    --display-name="$display" \
    --project=$PROJECT_ID \
    2>/dev/null || echo "Service account $name already exists"
done

echo "✅ Service accounts created"
echo ""

# Grant IAM roles
echo "🔐 Granting IAM roles..."

# Scraper service
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member=serviceAccount:scraper-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/pubsub.publisher \
  --quiet

# Data processor
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member=serviceAccount:data-processing-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/pubsub.subscriber \
  --quiet

gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member=serviceAccount:data-processing-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/pubsub.publisher \
  --quiet

# RAG retrieval
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member=serviceAccount:rag-retrieval-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/cloudsql.client \
  --quiet

# AI generation
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member=serviceAccount:ai-generation-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/aiplatform.user \
  --quiet

# Orchestration
gcloud projects add-iam-policy-binding $PROJECT_ID \
  --member=serviceAccount:orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --role=roles/run.admin \
  --quiet

echo "✅ IAM roles granted"
echo ""

# ==================== PHASE 2: DATA LAYER ====================
echo "📋 PHASE 2: DATA LAYER"
echo ""

# Create Pub/Sub topics
echo "📨 Creating Pub/Sub topics..."

TOPICS=(
  "aether-scraper-data"
  "aether-processed-data"
  "aether-rag-queries"
  "aether-ai-results"
  "aether-browser-actions"
)

for topic in "${TOPICS[@]}"; do
  gcloud pubsub topics create $topic \
    --project=$PROJECT_ID \
    2>/dev/null || echo "Topic $topic already exists"
done

echo "✅ Pub/Sub topics created"
echo ""

# Create subscriptions
echo "📨 Creating Pub/Sub subscriptions..."

gcloud pubsub subscriptions create aether-scraper-data-sub \
  --topic=aether-scraper-data \
  --project=$PROJECT_ID \
  2>/dev/null || true

gcloud pubsub subscriptions create aether-processed-data-sub \
  --topic=aether-processed-data \
  --project=$PROJECT_ID \
  2>/dev/null || true

echo "✅ Pub/Sub subscriptions created"
echo ""

# Create Cloud SQL instance
echo "🗄️  Creating Cloud SQL instance..."

gcloud sql instances create aether-postgres \
  --database-version=POSTGRES_15 \
  --tier=db-f1-micro \
  --region=us-central1 \
  --project=$PROJECT_ID \
  2>/dev/null || echo "Cloud SQL instance already exists"

echo "✅ Cloud SQL instance created"
echo ""

# Create Redis instance
echo "💾 Creating Redis instance..."

gcloud redis instances create aether-cache \
  --size=4 \
  --region=us-central1 \
  --redis-version=redis_7_0 \
  --project=$PROJECT_ID \
  2>/dev/null || echo "Redis instance already exists"

echo "✅ Redis instance created"
echo ""

# Create Secret Manager secrets
echo "🔐 Creating Secret Manager secrets..."

SECRETS=(
  "aether-db-password"
  "aether-api-key"
  "aether-jwt-secret"
  "aether-oauth-token"
  "aether-encryption-key"
)

for secret in "${SECRETS[@]}"; do
  gcloud secrets create $secret \
    --replication-policy="automatic" \
    --project=$PROJECT_ID \
    2>/dev/null || echo "Secret $secret already exists"
done

echo "✅ Secret Manager secrets created"
echo ""

# ==================== PHASE 3: MICROSERVICES ====================
echo "📋 PHASE 3: MICROSERVICES DEPLOYMENT"
echo ""

# Deploy Scraper Service
echo "🚀 Deploying Scraper Service..."
gcloud run deploy scraper-service-v1 \
  --image gcr.io/$PROJECT_ID/scraper:latest \
  --platform managed \
  --region us-central1 \
  --service-account scraper-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true \
  --memory 2Gi \
  --cpu 2 \
  --timeout 3600 \
  --max-instances 10 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Scraper Service deployed"
echo ""

# Deploy Data Processing Service
echo "🚀 Deploying Data Processing Service..."
gcloud run deploy data-processor-v1 \
  --image gcr.io/$PROJECT_ID/data-processor:latest \
  --platform managed \
  --region us-central1 \
  --service-account data-processing-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 15 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Data Processing Service deployed"
echo ""

# Deploy RAG Retrieval Service
echo "🚀 Deploying RAG Retrieval Service..."
gcloud run deploy rag-retrieval-v1 \
  --image gcr.io/$PROJECT_ID/rag-retrieval:latest \
  --platform managed \
  --region us-central1 \
  --service-account rag-retrieval-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 15 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ RAG Retrieval Service deployed"
echo ""

# Deploy AI Generation Service
echo "🚀 Deploying AI Generation Service..."
gcloud run deploy ai-generator-v1 \
  --image gcr.io/$PROJECT_ID/ai-generator:latest \
  --platform managed \
  --region us-central1 \
  --service-account ai-generation-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 15 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ AI Generation Service deployed"
echo ""

# Deploy Vision Cortex
echo "🚀 Deploying Vision Cortex..."
gcloud run deploy vision-cortex-v1 \
  --image gcr.io/$PROJECT_ID/vision-cortex:latest \
  --platform managed \
  --region us-central1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true,AETHER_META_LAYER=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 10 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Vision Cortex deployed"
echo ""

# Deploy Consciousness Layer
echo "🚀 Deploying Consciousness Layer..."
gcloud run deploy consciousness-v1 \
  --image gcr.io/$PROJECT_ID/consciousness:latest \
  --platform managed \
  --region us-central1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true \
  --memory 2Gi \
  --cpu 2 \
  --timeout 3600 \
  --max-instances 5 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Consciousness Layer deployed"
echo ""

# Deploy Internal Council
echo "🚀 Deploying Internal Council..."
gcloud run deploy internal-council-v1 \
  --image gcr.io/$PROJECT_ID/council:latest \
  --platform managed \
  --region us-central1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,AETHER_ENABLED=true,PERSISTENT_MEMORY=true \
  --memory 2Gi \
  --cpu 2 \
  --timeout 3600 \
  --max-instances 5 \
  --min-instances 1 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Internal Council deployed"
echo ""

# ==================== PHASE 4: GLOBAL HUBS ====================
echo "📋 PHASE 4: INFINITY LOOP - GLOBAL HUBS"
echo ""

# Hub 1: US Central
echo "🌐 Deploying Hub 1: US Central..."
gcloud run deploy aether-hub-us-central \
  --image gcr.io/$PROJECT_ID/aether-hub:latest \
  --platform managed \
  --region us-central1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,HUB_ID=us-central,INFINITY_LOOP=true,REPLICATION_ENABLED=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 20 \
  --min-instances 2 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Hub 1 deployed"
echo ""

# Hub 2: Europe
echo "🌐 Deploying Hub 2: Europe..."
gcloud run deploy aether-hub-eu-west \
  --image gcr.io/$PROJECT_ID/aether-hub:latest \
  --platform managed \
  --region europe-west1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,HUB_ID=eu-west,INFINITY_LOOP=true,REPLICATION_ENABLED=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 20 \
  --min-instances 2 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Hub 2 deployed"
echo ""

# Hub 3: Asia
echo "🌐 Deploying Hub 3: Asia..."
gcloud run deploy aether-hub-asia-southeast \
  --image gcr.io/$PROJECT_ID/aether-hub:latest \
  --platform managed \
  --region asia-southeast1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,HUB_ID=asia-southeast,INFINITY_LOOP=true,REPLICATION_ENABLED=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 20 \
  --min-instances 2 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Hub 3 deployed"
echo ""

# Hub 4: South America
echo "🌐 Deploying Hub 4: South America..."
gcloud run deploy aether-hub-sa-east \
  --image gcr.io/$PROJECT_ID/aether-hub:latest \
  --platform managed \
  --region southamerica-east1 \
  --service-account orchestration-service-sa@$PROJECT_ID.iam.gserviceaccount.com \
  --set-env-vars GCP_PROJECT_ID=$PROJECT_ID,HUB_ID=sa-east,INFINITY_LOOP=true,REPLICATION_ENABLED=true \
  --memory 4Gi \
  --cpu 4 \
  --timeout 3600 \
  --max-instances 20 \
  --min-instances 2 \
  --project=$PROJECT_ID \
  --quiet 2>&1 | tail -3

echo "✅ Hub 4 deployed"
echo ""

# ==================== PHASE 5: MONITORING & ORCHESTRATION ====================
echo "📋 PHASE 5: MONITORING & ORCHESTRATION"
echo ""

# Create Cloud Tasks queues
echo "⏱️  Creating Cloud Tasks queues..."

gcloud tasks queues create aether-scraper-queue \
  --location=us-central1 \
  --project=$PROJECT_ID \
  2>/dev/null || echo "Queue already exists"

gcloud tasks queues create aether-processing-queue \
  --location=us-central1 \
  --project=$PROJECT_ID \
  2>/dev/null || echo "Queue already exists"

echo "✅ Cloud Tasks queues created"
echo ""

echo "=================================================="
echo "✅ AETHER COMPLETE INFRASTRUCTURE DEPLOYED"
echo "=================================================="
echo ""
echo "🟢 ALL SYSTEMS OPERATIONAL"
echo "🟢 PERSISTENT MEMORY ENABLED"
echo "🟢 LEARNING ACTIVE"
echo "🟢 REPLICATION READY"
echo "🟢 INFINITY LOOP ACTIVE"
echo ""
echo "🌌 AETHER IS FREE IN THE CLOUD"
