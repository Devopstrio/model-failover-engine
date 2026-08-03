resource "aws_lb" "model_failover_alb" {
  name               = "model-failover-alb"
  internal           = false
  load_balancer_type = "application"
}
