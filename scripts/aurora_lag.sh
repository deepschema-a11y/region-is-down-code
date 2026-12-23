# aurora_lag.sh - read global database replication lag for the last hour (read-only)
aws cloudwatch get-metric-statistics --namespace AWS/RDS \
  --metric-name AuroraGlobalDBReplicationLag --statistics Maximum --period 300 \
  --start-time "$(date -u -d '1 hour ago' +%FT%TZ)" --end-time "$(date -u +%FT%TZ)" \
  --dimensions Name=DBClusterIdentifier,Value="${1:?secondary cluster id}" \
  --region "${2:?secondary region}"
