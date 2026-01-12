#!/bin/bash
# GCP Infrastructure Setup for AETHER

PROJECT_ID="infinity-x-one-systems"

echo "🚀 Setting up GCP infrastructure for AETHER"

# Enable APIs
gcloud services enable run.googleapis.com pubsub.googleapis.com sql-component.googleapis.com redis.googleapis.com secretmanager.googleapis.com logging.googleapis.com monitoring.googleapis.com cloudtasks.googleapis.com

# Create service accounts
gcloud iam service-accounts create scraper-service-sa --display-name="Scraper Service"
gcloud iam service-accounts create data-processing-service-sa --display-name="Data Processing Service"
gcloud iam service-accounts create rag-retrieval-service-sa --display-name="RAG Retrieval Service"
gcloud iam service-accounts create ai-generation-service-sa --display-name="AI Generation Service"
gcloud iam service-accounts create frontend-service-sa --display-name="Frontend Service"
gcloud iam service-accounts create orchestration-service-sa --display-name="Orchestration Service"

# Create Pub/Sub topics
gcloud pubsub topics create aether-scraper-data
gcloud pubsub topics create aether-processed-data
gcloud pubsub topics create aether-rag-queries
gcloud pubsub topics create aether-ai-results
gcloud pubsub topics create aether-browser-actions

echo "✅ GCP infrastructure setup complete"
