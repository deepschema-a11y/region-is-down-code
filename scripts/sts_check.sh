# sts_check.sh - show which STS endpoint a shell would use (read-only)
echo "region=${AWS_REGION:-unset}"
echo "sts setting=${AWS_STS_REGIONAL_ENDPOINTS:-sdk default}"
aws sts get-caller-identity --region "${AWS_REGION:?set AWS_REGION}"
