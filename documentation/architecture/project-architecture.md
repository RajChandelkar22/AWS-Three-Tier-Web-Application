# AWS Three-Tier Web Application Architecture

## 1. Project Objective

Build a secure and scalable three-tier web application using AWS services.

## 2. Architecture Layers

### Presentation Layer
- Application Load Balancer
- Receives incoming HTTP requests.

### Application Layer
- Amazon EC2
- Amazon Linux 2023
- Python web application

### Database Layer
- Amazon RDS
- MySQL database
- Private network access

## 3. AWS Networking

VPC CIDR: 10.0.0.0/16

Public Subnet 1: 10.0.1.0/24
Public Subnet 2: 10.0.2.0/24

Private Subnet 1: 10.0.11.0/24
Private Subnet 2: 10.0.12.0/24

Availability Zones: 2

## 4. AWS Services

- Amazon VPC
- Amazon EC2
- Application Load Balancer
- Auto Scaling Group
- Amazon RDS MySQL
- AWS IAM
- Amazon CloudWatch

## 5. Security Objectives

- Restrict access using Security Groups.
- Keep the database in private subnets.
- Apply least privilege IAM permissions.
- Avoid exposing credentials in GitHub.
- Monitor infrastructure using CloudWatch.

## 6. Project Testing

- Network connectivity testing.
- Application deployment testing.
- Database connectivity testing.
- Load balancing testing.
- Security and monitoring testing.

## 7. Cost Management

Use eligible free-tier resources where possible.
Check AWS pricing before creating resources.
Delete billable resources when testing is complete.
