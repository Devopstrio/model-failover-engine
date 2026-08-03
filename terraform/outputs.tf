output "vpc_id" {
  value       = module.network.vpc_id
  description = "VPC ID"
}

output "redis_endpoint" {
  value       = module.retry_state.redis_endpoint
  description = "Redis Retry State Host Endpoint"
}

output "alb_dns_name" {
  value       = module.failover_broker.alb_dns_name
  description = "Failover Broker ALB DNS Name"
}
