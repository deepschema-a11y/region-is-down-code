# first_look.sh - read-only commands to start with
aws sts get-caller-identity --region "${STANDBY:?set STANDBY}"
aws health describe-events --region us-east-1 --filter eventStatusCodes=open || echo "health API unavailable or not on your support plan"
aws cloudwatch describe-alarms --state-value ALARM --region "$STANDBY" --query 'MetricAlarms[].AlarmName'
