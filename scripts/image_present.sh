# image_present.sh - confirm a tag exists in the standby registry (read-only)
aws ecr describe-images --region "${1:?region}" \
  --repository-name "${2:?repo}" --image-ids imageTag="${3:?tag}" \
  --query 'imageDetails[0].imageDigest' --output text
