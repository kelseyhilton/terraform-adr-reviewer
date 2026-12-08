terraform {
  required_version = ">= 1.11"
  required_providers {
    anthropic = {
      source  = "anthropics/anthropic"
      version = "0.1.0"
    }
  }
}

variable "organization_id" {
  type = string
}

variable "workspace_id" {
  type = string
}

variable "model_id" {
  type    = string
  default = "claude-sonnet-5-5"
}

variable "deletion_protection" {
  type    = bool
  default = false
}

provider "anthropic" {
  organization_id = var.organization_id
  workspace_id    = var.workspace_id
}

resource "anthropic_beta_environment" "sandbox" {
  name                = "aa-adr-reviewer-sandbox"
  deletion_protection = var.deletion_protection
  config = {
    cloud = {
      networking = {
        limited = {
          allow_package_managers = false
        }
      }
    }
  }
}

resource "anthropic_beta_agent" "reviewer" {
  name                = "aa-adr-reviewer"
  description         = "Reviews architecture decisions."
  deletion_protection = var.deletion_protection
  model = {
    id = var.model_id
  }
  system = file("${path.module}/instructions.md")
  tools = [
    {
      agent_toolset_20260401 = {
        configs = [
          { web_search = { enabled = false } },
          { web_fetch = { enabled = false } },
        ]
      }
    },
  ]
}

output "agent_id" {
  value = anthropic_beta_agent.reviewer.id
}

output "agent_version" {
  value = anthropic_beta_agent.reviewer.version
}

output "environment_id" {
  value = anthropic_beta_environment.sandbox.id
}
