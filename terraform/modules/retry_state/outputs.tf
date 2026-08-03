output "redis_endpoint" {
  value       = aws_elasticache_cluster.failover_retry_redis.cache_nodes[0].address
  description = "ElastiCache Redis Host Endpoint"
}
