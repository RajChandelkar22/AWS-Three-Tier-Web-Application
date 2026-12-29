# AWS CloudStack – Web Application Architecture

A cloud-hosted web application deployed on Amazon Web Services (AWS), demonstrating practical knowledge of cloud infrastructure, Linux administration, networking, application deployment, and security configuration.

## Project Overview

CloudStack is a Python FastAPI application deployed on an Amazon EC2 instance running Amazon Linux 2023.

An internet-facing Application Load Balancer distributes incoming HTTP requests to the application through a configured target group. The infrastructure uses a custom Amazon VPC, public and private subnets, security groups, and IAM-based access through AWS Systems Manager Session Manager.

## Architecture

```mermaid
flowchart TD
    A[Internet / Users] --> B[Application Load Balancer]
    B -->|HTTP : 80| C[Target Group]
    C -->|HTTP : 8000| D[Amazon EC2]
    D --> E[Amazon Linux 2023]
    E --> F[FastAPI Application]
    F --> G[Homepage /]
    F --> H[Health Check /health]
```

## AWS Services and Technologies

| Technology                 | Purpose                                  |
| -------------------------- | ---------------------------------------- |
| Amazon VPC                 | Isolated cloud network                   |
| Public and Private Subnets | Network segmentation                     |
| Internet Gateway           | Internet connectivity for public subnets |
| Route Tables               | Traffic routing                          |
| Amazon EC2                 | Application hosting                      |
| Application Load Balancer  | Incoming HTTP traffic distribution       |
| Target Group               | EC2 registration and health checks       |
| AWS IAM                    | Instance permissions                     |
| AWS Systems Manager        | Secure instance access                   |
| Security Groups            | Network traffic control                  |
| Amazon Linux 2023          | Server operating system                  |
| Python and FastAPI         | Web application                          |
| Uvicorn                    | Application server                       |
| systemd                    | Application service management           |
| Git and GitHub             | Version control and documentation        |

## Network Architecture

**VPC CIDR:** `10.0.0.0/16`

**AWS Region:** `ap-southeast-2` (Sydney)

### Public Subnets

| Subnet   | CIDR          | Availability Zone |
| -------- | ------------- | ----------------- |
| Public-A | `10.0.1.0/24` | ap-southeast-2a   |
| Public-B | `10.0.2.0/24` | ap-southeast-2b   |

### Private Subnets

| Subnet    | CIDR           | Availability Zone |
| --------- | -------------- | ----------------- |
| Private-A | `10.0.11.0/24` | ap-southeast-2a   |
| Private-B | `10.0.12.0/24` | ap-southeast-2b   |

The public route table uses an Internet Gateway for internet-bound traffic. The private route table contains only the local VPC route. No NAT Gateway was deployed.

## Security Implementation

- Configured separate security groups for the load balancer, application, and planned database tier.
- Allowed HTTP traffic on port 80 to the load balancer.
- Restricted application traffic on port 8000 to the load balancer security group.
- Prepared a database security group allowing MySQL traffic on port 3306 from the application security group.
- Attached an IAM role with `AmazonSSMManagedInstanceCore`.
- Used Systems Manager Session Manager instead of inbound SSH access.

## Application Endpoints

### Homepage

`GET /`

Example response:

```json
{
  "message": "Welcome to CloudStack!",
  "status": "Application is running",
  "platform": "AWS EC2"
}
```

### Health Check

`GET /health`

Example response:

```json
{
  "status": "healthy"
}
```

## Deployment and Validation

The following implementation and tests were completed:

- Created a custom VPC and subnet architecture.
- Configured Internet Gateway and route tables.
- Launched an Amazon Linux 2023 EC2 instance.
- Configured IAM role and Systems Manager access.
- Deployed the FastAPI application using Python and Uvicorn.
- Configured the application as a systemd service.
- Created an Application Load Balancer and target group.
- Configured `/health` as the target health check.
- Verified that the EC2 target became healthy.
- Tested the homepage and health-check endpoints through the ALB DNS name.

## Repository Structure

```text
AWS-Three-Tier-Web-Application/
│
├── application/
│   ├── main.py
│   └── requirements.txt
│
├── documentation/
│   └── architecture/
│       └── project-architecture.md
│
├── screenshots/
│   ├── aws/
│   └── testing/
│
├── infrastructure/
├── .gitignore
└── README.md
```

## Current Implementation Scope

### Implemented

- VPC and subnet configuration
- Internet Gateway and route tables
- Security groups
- EC2 application hosting
- IAM role and Systems Manager access
- FastAPI application deployment
- systemd service configuration
- Application Load Balancer
- Target group and health checks

### Not Implemented

- Amazon RDS MySQL
- EC2 Auto Scaling Group
- CloudWatch dashboards and alarms
- HTTPS and custom domain

These are potential future enhancements and are not part of the current implementation.

## Future Enhancements

- Integrate Amazon RDS in private subnets.
- Configure EC2 Auto Scaling.
- Implement CloudWatch monitoring and alarms.
- Configure HTTPS using AWS Certificate Manager.
- Automate infrastructure deployment.

## Learning Outcomes

This project provided practical experience with:

- AWS networking and VPC design
- EC2 provisioning and Linux administration
- IAM roles and secure instance access
- Security group configuration
- Application deployment using Python
- systemd service management
- Load balancing and health checks
- Git and GitHub project documentation

## Deployment Status

The application was successfully deployed and tested on AWS EC2
behind an Application Load Balancer.

The EC2 target passed its health checks, and both application
endpoints were verified through the load balancer.

AWS resources were terminated after testing to avoid ongoing
infrastructure costs. The repository preserves the application
source code and deployment documentation.

## Author

**Raj Chandelkar**

AWS | Linux | Cloud Computing | Python

---

This project was developed as a hands-on learning project to demonstrate practical AWS cloud infrastructure and application deployment skills.

## Deployment Status

The application was successfully deployed and tested on Amazon EC2 behind an Application Load Balancer.

The EC2 target passed its health checks, and both application endpoints were verified through the load balancer.

AWS resources were terminated after testing to avoid ongoing infrastructure costs. This repository preserves the application source code and architecture documentation.
