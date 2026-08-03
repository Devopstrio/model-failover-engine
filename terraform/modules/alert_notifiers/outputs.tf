output "alarm_arn" {
  value       = aws_cloudwatch_metric_alarm.failover_event_alarm.arn
  description = "CloudWatch Alarm ARN"
}
