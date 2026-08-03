output "vpc_id" {
  value       = aws_vpc.model_failover_vpc.id
  description = "Provisioned VPC ID"
}
