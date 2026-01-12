# 🌌 Infinity Intelligence System - Operations Runbook

**Last Updated:** January 10, 2026  
**System Status:** 🟢 OPERATIONAL  
**Uptime:** 24/7 Autonomous  

---

## Daily Operations

### Morning Checklist

```bash
# 1. Check system health
gcloud run services list --project=infinity-x-one-systems

# 2. Verify Pub/Sub message flow
gcloud pubsub subscriptions describe scraper-output-sub \
  --project=infinity-x-one-systems

# 3. Check database connectivity
gcloud sql instances describe infinity-intelligence-db \
  --project=infinity-x-one-systems

# 4. Verify Redis is running
gcloud redis instances describe infinity-cache \
  --location=us-central1 \
  --project=infinity-x-one-systems

# 5. Check recent logs
gcloud logging read "resource.type=cloud_run_revision" \
  --project=infinity-x-one-systems \
  --limit 20
```

### Starting a Scraping Job

```bash
# Publish job to scraper-tasks queue
gcloud tasks create scraper-job-001 \
  --queue=scraper-tasks \
  --location=us-central1 \
  --http-method=POST \
  --uri=https://scraper-service-xxxxx.run.app/scrape \
  --message-body='{"source": "real_estate", "region": "florida"}' \
  --project=infinity-x-one-systems
```

---

## Monitoring & Alerts

### Key Metrics to Watch

| Metric | Threshold | Action |
|--------|-----------|--------|
| Pub/Sub Queue Depth | > 10,000 messages | Scale up processors |
| Service CPU Usage | > 80% | Increase instance count |
| Service Memory Usage | > 85% | Increase memory allocation |
| Database Connections | > 80 | Check for connection leaks |
| Error Rate | > 1% | Investigate logs |
| Latency (p99) | > 30s | Profile service |

---

## Troubleshooting

### Service Not Responding

```bash
# Check service status
gcloud run services describe scraper-service \
  --project=infinity-x-one-systems

# View recent logs
gcloud logging read "resource.labels.service_name=scraper-service" \
  --project=infinity-x-one-systems \
  --limit 50

# Restart service
cd /tmp/scraper-service
gcloud run deploy scraper-service --source . \
  --project=infinity-x-one-systems
```

### Messages Not Flowing

```bash
# Check subscription status
gcloud pubsub subscriptions describe scraper-output-sub \
  --project=infinity-x-one-systems

# Check for dead letter messages
gcloud pubsub subscriptions pull scraper-output-sub \
  --limit=100 \
  --project=infinity-x-one-systems
```

### Database Connection Issues

```bash
# Check Cloud SQL instance
gcloud sql instances describe infinity-intelligence-db \
  --project=infinity-x-one-systems

# Restart instance if needed
gcloud sql instances restart infinity-intelligence-db \
  --project=infinity-x-one-systems
```

---

## Scaling & Performance

### Scaling Scraper Service

```bash
# Increase max instances
gcloud run services update scraper-service \
  --max-instances=200 \
  --project=infinity-x-one-systems

# Increase memory
gcloud run services update scraper-service \
  --memory=4Gi \
  --project=infinity-x-one-systems

# Increase CPU
gcloud run services update scraper-service \
  --cpu=4 \
  --project=infinity-x-one-systems
```

### Scaling Database

```bash
# Increase Cloud SQL tier
gcloud sql instances patch infinity-intelligence-db \
  --tier=db-custom-8-32768 \
  --project=infinity-x-one-systems
```

---

## Disaster Recovery

### Backup Strategy

```bash
# Cloud SQL automated backups (daily at 02:00 UTC)
gcloud sql backups list \
  --instance=infinity-intelligence-db \
  --project=infinity-x-one-systems

# Create on-demand backup
gcloud sql backups create \
  --instance=infinity-intelligence-db \
  --project=infinity-x-one-systems
```

### Recovery Procedures

```bash
# Restore from backup
gcloud sql backups restore BACKUP_ID \
  --backup-instance=infinity-intelligence-db \
  --project=infinity-x-one-systems
```

---

## Security & Compliance

### Access Control

```bash
# View IAM bindings
gcloud projects get-iam-policy infinity-x-one-systems

# Add user to project
gcloud projects add-iam-policy-binding infinity-x-one-systems \
  --member=user:admin@example.com \
  --role=roles/editor
```

### Secret Rotation

```bash
# Update secret value
echo "new-secret-value" | gcloud secrets versions add scraper-api-keys \
  --data-file=- \
  --project=infinity-x-one-systems

# View secret versions
gcloud secrets versions list scraper-api-keys \
  --project=infinity-x-one-systems
```

---

## Emergency Procedures

### System Shutdown

```bash
# Stop all services
gcloud run services update scraper-service --no-traffic \
  --project=infinity-x-one-systems

gcloud run services update data-processor-service --no-traffic \
  --project=infinity-x-one-systems

gcloud run services update rag-retrieval-service --no-traffic \
  --project=infinity-x-one-systems

gcloud run services update ai-generation-service --no-traffic \
  --project=infinity-x-one-systems

gcloud run services update frontend-service --no-traffic \
  --project=infinity-x-one-systems
```

### System Restart

```bash
# Restart all services
gcloud run services update scraper-service --traffic=100 \
  --project=infinity-x-one-systems

gcloud run services update data-processor-service --traffic=100 \
  --project=infinity-x-one-systems

gcloud run services update rag-retrieval-service --traffic=100 \
  --project=infinity-x-one-systems

gcloud run services update ai-generation-service --traffic=100 \
  --project=infinity-x-one-systems

gcloud run services update frontend-service --traffic=100 \
  --project=infinity-x-one-systems
```

---

**Last Reviewed:** January 10, 2026  
**Next Review:** January 17, 2026  
**Owner:** Infinity Intelligence Operations Team
