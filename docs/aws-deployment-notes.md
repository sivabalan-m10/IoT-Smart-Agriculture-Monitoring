# AWS Deployment Notes

No AWS resources are provisioned by this repository yet. Choose services only after confirming the required architecture and budget.

Possible future architecture:
- Application hosting: AWS App Runner, Elastic Beanstalk, or an EC2 instance.
- Image/object storage: Amazon S3.
- API/backend (if separated from Streamlit): AWS App Runner or ECS.
- Sensor ingestion (if using supported IoT devices): AWS IoT Core.
- Secrets: environment variables or AWS Secrets Manager.

Before deployment:
1. Select and document the actual sensor board and communication protocol.
2. Train and evaluate a YOLOv11 model on a properly labelled leaf-disease dataset.
3. Store model weights securely; do not commit large weights or credentials.
4. Estimate AWS costs and configure access with least privilege.
5. Add deployment instructions and screenshots after a real deployment.

This document is a plan, not evidence that AWS integration has been completed.
