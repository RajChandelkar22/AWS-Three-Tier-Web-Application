# AWS CloudStack – Web Application Architecture

## 1. Project Overview

CloudStack is a web application deployed on AWS using Amazon VPC,
Amazon EC2, an Application Load Balancer, IAM and Linux system
administration.

The project demonstrates practical cloud infrastructure deployment,
network segmentation, security group configuration, application
hosting and load balancer integration.

## 2. Architecture

The implemented request flow is:

Internet
   |
   v
Application Load Balancer (HTTP:80)
   |
   v
Target Group (HTTP:8000)
   |
   v
Amazon EC2 – Amazon Linux 2023
   |
   v
FastAPI Application

## 3. AWS Networking

VPC Name: CloudStack-VPC
VPC CIDR: 10.0.0.0/16
AWS Region: ap-southeast-2 (Sydney)

### Public Subnets

| Subnet | CIDR | Availability Zone |
|---|---|---|
| CloudStack-Public-A | 10.0.1.0/24 | ap-southeast-2a |
| CloudStack-Public-B | 10.0.2.0/24 | ap-southeast-2b |

### Private Subnets

| Subnet | CIDR | Availability Zone |
|---|---|---|
| CloudStack-Private-A | 10.0.11.0/24 | ap-southeast-2a |
| CloudStack-Private-B | 10.0.12.0/24 | ap-southeast-2b |

Both private subnets are configured without a NAT Gateway or
internet route. They are reserved for potential future services.

### Internet Connectivity

- An Internet Gateway is attached to the VPC.
- The public route table routes internet-bound traffic through
  the Internet Gateway.
- Both public subnets are associated with the public route table.
- Private subnets use a separate route table with only the local
  VPC route.

## 4. Application Infrastructure

### Application Load Balancer

Name: CloudStack-ALB
Scheme: Internet-facing
IP address type: IPv4
Listener: HTTP port 80

The ALB receives incoming requests and forwards them to the
CloudStack-App-TG target group.

### Target Group

Name: CloudStack-App-TG
Protocol: HTTP
Port: 8000
Health check path: /health
Success code: 200

Registered target: CloudStack-App-Server

### EC2 Instance

Name: CloudStack-App-Server
Operating System: Amazon Linux 2023
Instance type: t3.micro
Application: FastAPI
Application server: Uvicorn
Application port: 8000

The application runs as a systemd service and is configured
to start automatically when the instance boots.

## 5. Security Configuration

### Security Groups

| Security Group | Inbound Rule | Source |
|---|---|---|
| CloudStack-ALB-SG | TCP 80 | 0.0.0.0/0 |
| CloudStack-App-SG | TCP 8000 | CloudStack-ALB-SG |
| CloudStack-DB-SG | TCP 3306 | CloudStack-App-SG |

The database security group has been created for a future
database integration. No RDS database is currently deployed.

### IAM and Instance Access

- An EC2 IAM role is configured.
- AmazonSSMManagedInstanceCore is attached to the role.
- AWS Systems Manager Session Manager is used for instance access.
- No inbound SSH rule is configured on the application
  security group.

## 6. Application Endpoints

### Homepage

GET /

Example response:

{
  "message": "Welcome to CloudStack!",
  "status": "Application is running",
  "platform": "AWS EC2"
}

### Health Check

GET /health

Example response:

{
  "status": "healthy"
}

## 7. Testing and Validation

The following tests have been completed:

- FastAPI application starts successfully.
- Homepage endpoint responds successfully.
- Health endpoint responds successfully.
- systemd service is active and enabled.
- EC2 instance is registered in the Target Group.
- Target Group reports the EC2 instance as Healthy.
- Application is accessible through the ALB DNS name.

## 8. Current Project Scope

Implemented:

- Amazon VPC and subnet configuration.
- Internet Gateway and route tables.
- Security Groups.
- EC2 deployment using Amazon Linux 2023.
- IAM role and Systems Manager access.
- FastAPI application deployment.
- Linux systemd service management.
- Application Load Balancer.
- Target Group and health checks.

Not implemented:

- Amazon RDS MySQL.
- Auto Scaling Group.
- CloudWatch monitoring and alarms.
- HTTPS and custom domain configuration.

## 9. Future Enhancements

Potential future improvements include:

- Deploying Amazon RDS MySQL in private subnets.
- Integrating the application with a database.
- Configuring EC2 Auto Scaling.
- Adding CloudWatch dashboards and alarms.
- Enabling HTTPS using AWS Certificate Manager.
- Automating infrastructure deployment.

## 10. Cost Management

This project uses AWS resources that may generate charges.

Before creating resources:

- Review AWS pricing.
- Monitor account billing.
- Avoid unnecessary running resources.
- Delete billable resources when testing is complete.

