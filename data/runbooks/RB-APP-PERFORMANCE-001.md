# RB-APP-PERFORMANCE-001 - High Application Response Time

## Purpose

Troubleshoot increased response times in an Azure App Service application.

## Trigger

This runbook is triggered when application response time exceeds the configured threshold.

## Severity Guidelines

- P1: Response time >= 5000 ms
- P2: Response time between 3000 and 4999 ms
- P3: Response time between 2000 and 2999 ms
- P4: Response time below 2000 ms

## Initial Investigation

1. Confirm the response-time alert.
2. Review Application Insights performance metrics.
3. Identify slow endpoints.
4. Check application exceptions.
5. Check database response time.
6. Check external dependencies.
7. Review recent deployments.

## Possible Causes

Common causes include:

- Slow database queries
- Application resource constraints
- External API latency
- Increased traffic
- Inefficient application code
- Network latency
- Recent application changes

## Recommended Remediation

1. Identify the slow application component.
2. Review Application Insights traces.
3. Check database performance.
4. Check dependent services.
5. Scale the application if resource utilization is high and scaling is appropriate.
6. Roll back a recent deployment if it caused the performance degradation.

## Validation

After remediation:

1. Confirm response time returns to normal.
2. Verify application availability.
3. Check error rates.
4. Confirm database performance.
5. Monitor the application for recurring latency.

## Escalation

Escalate if:

- Response time remains high.
- Database performance is degraded.
- An external dependency is failing.
- Application code changes are required.
- Multiple applications experience latency.

## Safety

Scaling changes and deployment rollbacks must follow approved change-management procedures.

## Related Azure Services

- Azure App Service
- Application Insights
- Azure Monitor
- Azure SQL
- Log Analytics