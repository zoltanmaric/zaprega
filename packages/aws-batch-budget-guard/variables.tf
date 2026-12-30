terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = ">= 6.0"
    }
    archive = {
      source  = "hashicorp/archive"
      version = ">= 2.7"
    }
  }
}

variable "budget_name" {
  type        = string
  nullable    = false
  description = "Existing account-wide monthly USD cost budget."
  validation {
    condition     = can(regex("^[^*?,]+$", var.budget_name))
    error_message = "Provide one exact budget name without IAM wildcards or commas."
  }
}

variable "queue_names" {
  type        = set(string)
  nullable    = false
  description = "Existing Batch queues in the selected account and region."
  validation {
    condition = length(var.queue_names) > 0 && alltrue([
      for name in var.queue_names : can(regex("^[A-Za-z0-9_-]{1,128}$", name))
    ])
    error_message = "Provide at least one valid Batch queue name."
  }
}

variable "batch_region" {
  type        = string
  nullable    = false
  description = "AWS region containing all selected Batch queues."
  validation {
    condition     = can(regex("^[a-z]{2}-[a-z-]+-[0-9]+$", var.batch_region))
    error_message = "Provide a single AWS region."
  }
}

variable "thresholds_usd" {
  type        = object({ block = number, stop = number })
  nullable    = false
  description = "Monthly USD usage to disable submissions and then stop outstanding jobs."
  validation {
    condition     = var.thresholds_usd.block > 0 && var.thresholds_usd.stop > var.thresholds_usd.block
    error_message = "The stop threshold must exceed a positive block threshold."
  }
}
