resource "aws_cloudwatch_metric_alarm" "failover_event_alarm" {
  alarm_name          = "model-failover-cascade-triggered"
  comparison_operator = "GreaterThanOrEqualToThreshold"
  evaluation_periods  = 1
  metric_name         = "FailoverTriggerCount"
  namespace           = "Devopstrio/ModelFailover"
  period              = 60
  statistic           = "Sum"
  threshold           = 5
  alarm_description   = "Alarm when model failover cascade is triggered frequently"
}
