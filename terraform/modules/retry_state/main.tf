resource "aws_elasticache_cluster" "failover_retry_redis" {
  cluster_id           = "model-failover-retry-state"
  engine               = "redis"
  node_type            = "cache.t4g.micro"
  num_cache_nodes      = 1
  parameter_group_name = "default.redis7"
  port                 = 6379
}
