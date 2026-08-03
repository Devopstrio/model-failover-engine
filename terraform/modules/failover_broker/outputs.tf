output "alb_dns_name" {
  value       = aws_lb.model_failover_alb.dns_name
  description = "ALB DNS Endpoint Name"
}
