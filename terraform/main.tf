terraform {
  required_version = ">= 1.6.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.50.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

module "network" {
  source      = "./modules/network"
  vpc_cidr    = var.vpc_cidr
  environment = var.environment
}

module "retry_state" {
  source     = "./modules/retry_state"
  cluster_id = "model-failover-redis-${var.environment}"
}

module "alert_notifiers" {
  source     = "./modules/alert_notifiers"
  alarm_name = "failover-triggers-${var.environment}"
}

module "failover_broker" {
  source   = "./modules/failover_broker"
  alb_name = "model-failover-alb-${var.environment}"
}
