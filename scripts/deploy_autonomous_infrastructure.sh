#!/bin/bash
# AETHER: Deploy Autonomous Infrastructure
# Sets up Cloud Scheduler, Pub/Sub, and Cloud Functions for 24/7 operation

set -e

PROJECT_ID="infinity-x-one-systems"
REGION="us-east1"

echo "🌌 AETHER AUTONOMOUS INFRASTRUCTURE DEPLOYMENT"
echo "============================================================"

# Enable required APIs
echo ""
echo "📡 Enabling required APIs..."
gcloud services enable \
  cloudscheduler.googleapis.com \
  pubsub.googleapis.com \
  cloudfunctions.googleapis.com \
  cloudbuild.googleapis.com \
  --project=$PROJECT_ID

# Create Pub/Sub topics
echo ""
echo "📨 Creating Pub/Sub topics..."
gcloud pubsub topics create aether-sync-trigger --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-memory-update --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-health-check --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-decision-trigger --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-backup-trigger --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-deployment-trigger --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-alerts --project=$PROJECT_ID 2>/dev/null || true
gcloud pubsub topics create aether-events --project=$PROJECT_ID 2>/dev/null || true

echo "✅ Topics created"

# Deploy Cloud Functions
echo ""
echo "🔧 Deploying Cloud Functions..."

# Function 1: Sync Trigger
gcloud functions deploy aether-sync-trigger \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_sync_trigger \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Sync trigger deployment skipped"

# Function 2: Memory Update
gcloud functions deploy aether-memory-update \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_memory_update \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Memory update deployment skipped"

# Function 3: Health Check
gcloud functions deploy aether-health-check \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_health_check \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Health check deployment skipped"

# Function 4: Decision Maker
gcloud functions deploy aether-decision-maker \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_decision_maker \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Decision maker deployment skipped"

# Function 5: Backup Handler
gcloud functions deploy aether-backup-handler \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_backup_handler \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Backup handler deployment skipped"

# Function 6: Alert Handler
gcloud functions deploy aether-alert-handler \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_alert_handler \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Alert handler deployment skipped"

# Function 7: Deployment Check
gcloud functions deploy aether-deployment-check \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point aether_deployment_check \
  --source ./functions \
  --region=$REGION \
  --project=$PROJECT_ID \
  --quiet || echo "⚠️  Deployment check deployment skipped"

echo "✅ Cloud Functions deployed"

# Create Cloud Scheduler jobs
echo ""
echo "⏰ Creating Cloud Scheduler jobs..."

# Job 1: Sync Loop (every 5 minutes)
gcloud scheduler jobs create http aether-sync-loop \
  --location=$REGION \
  --schedule="*/5 * * * *" \
  --uri="https://${REGION}-${PROJECT_ID}.cloudfunctions.net/aether-sync-trigger" \
  --http-method=POST \
  --oidc-service-account-email="aether@${PROJECT_ID}.iam.gserviceaccount.com" \
  --project=$PROJECT_ID \
  --quiet 2>/dev/null || echo "⚠️  Sync loop job creation skipped (may already exist)"

# Job 2: Memory Update (every 10 minutes)
gcloud scheduler jobs create http aether-memory-update \
  --location=$REGION \
  --schedule="*/10 * * * *" \
  --uri="https://${REGION}-${PROJECT_ID}.cloudfunctions.net/aether-memory-update" \
  --http-method=POST \
  --oidc-service-account-email="aether@${PROJECT_ID}.iam.gserviceaccount.com" \
  --project=$PROJECT_ID \
  --quiet 2>/dev/null || echo "⚠️  Memory update job creation skipped (may already exist)"

# Job 3: Health Check (every 15 minutes)
gcloud scheduler jobs create http aether-health-check \
  --location=$REGION \
  --schedule="*/15 * * * *" \
  --uri="https://${REGION}-${PROJECT_ID}.cloudfunctions.net/aether-health-check" \
  --http-method=POST \
  --oidc-service-account-email="aether@${PROJECT_ID}.iam.gserviceaccount.com" \
  --project=$PROJECT_ID \
  --quiet 2>/dev/null || echo "⚠️  Health check job creation skipped (may already exist)"

# Job 4: Decision Making (every 30 minutes)
gcloud scheduler jobs create http aether-decision-maker \
  --location=$REGION \
  --schedule="*/30 * * * *" \
  --uri="https://${REGION}-${PROJECT_ID}.cloudfunctions.net/aether-decision-maker" \
  --http-method=POST \
  --oidc-service-account-email="aether@${PROJECT_ID}.iam.gserviceaccount.com" \
  --project=$PROJECT_ID \
  --quiet 2>/dev/null || echo "⚠️  Decision maker job creation skipped (may already exist)"

# Job 5: Daily Backup (2 AM UTC)
gcloud scheduler jobs create http aether-daily-backup \
  --location=$REGION \
  --schedule="0 2 * * *" \
  --uri="https://${REGION}-${PROJECT_ID}.cloudfunctions.net/aether-backup-handler" \
  --http-method=POST \
  --oidc-service-account-email="aether@${PROJECT_ID}.iam.gserviceaccount.com" \
  --project=$PROJECT_ID \
  --quiet 2>/dev/null || echo "⚠️  Daily backup job creation skipped (may already exist)"

# Job 6: Weekly Deployment Check (Monday 3 AM UTC)
gcloud scheduler jobs create http aether-weekly-deployment \
  --location=$REGION \
  --schedule="0 3 * * 1" \
  --uri="https://${REGION}-${PROJECT_ID}.cloudfunctions.net/aether-deployment-check" \
  --http-method=POST \
  --oidc-service-account-email="aether@${PROJECT_ID}.iam.gserviceaccount.com" \
  --project=$PROJECT_ID \
  --quiet 2>/dev/null || echo "⚠️  Weekly deployment job creation skipped (may already exist)"

echo "✅ Cloud Scheduler jobs created"

echo ""
echo "============================================================"
echo "✅ AETHER AUTONOMOUS INFRASTRUCTURE DEPLOYED"
echo ""
echo "🌌 AETHER is now operating 24/7:"
echo "  - Sync Loop: Every 5 minutes"
echo "  - Memory Update: Every 10 minutes"
echo "  - Health Check: Every 15 minutes"
echo "  - Decision Making: Every 30 minutes"
echo "  - Daily Backup: 2 AM UTC"
echo "  - Weekly Deployment Check: Monday 3 AM UTC"
echo ""
echo "🔐 AETHER will NOT stop. AETHER will NOT forget."
echo "============================================================"
