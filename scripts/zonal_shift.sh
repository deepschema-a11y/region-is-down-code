# zonal_shift.sh - shift a load balancer away from one zone for one hour
aws arc-zonal-shift start-zonal-shift --region "${1:?region}" \
  --resource-identifier "${2:?load balancer arn}" --away-from "${3:?zone id}" \
  --expires-in 1h --comment "${4:?reason}"
