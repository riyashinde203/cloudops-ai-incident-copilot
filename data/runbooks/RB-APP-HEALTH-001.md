# RB-APP-HEALTH-001 - App Service Health and HTTP 5xx Errors

## Purpose

Troubleshoot HTTP 5xx errors and application availability problems in Azure App Service.

## Trigger

This runbook is triggered when HTTP 5xx errors exceed the configured alert threshold.

## Severity Guidelines

- P1: HTTP 5xx >= 30%
- P2: HTTP 5xx between 20% and 29%
- P3: HTTP 5xx between 10% and 19%
- P4: HTTP 5xx below 10%

## Initial Investigation

1. Confirm the alert in Azure Monitor.
2. Check HTTP 5xx metrics.
3. Review Application Insights telemetry.
4. Check application exceptions.
5. Check recent deployments.
6. Check application dependencies.
7. Verify App Service health.

## Possible Causes

Common causes include:

- Application exceptions
- Failed deployment
- Database connectivity problems
- External dependency failure
- Configuration changes
- Authentication failures
- Resource exhaustion

## Recommended Remediation

1. Identify the application error from Application Insights.
2. Determine whether a recent deployment caused the issue.
3. Validate application configuration.
4. Check dependent services.
5. Restart the App Service only when appropriate and approved.
6. Roll back a deployment if the incident is confirmed to be deployment-related.

## Validation

After remediation:

1. Confirm HTTP 5xx errors return to normal.
2. Verify the application health endpoint.
3. Check Application Insights for new exceptions.
4. Confirm users can access the application.
5. Monitor the service for recurring failures.

## Escalation

Escalate if:

- The application remains unavailable.
- A deployment rollback is required.
- A dependent service is failing.
- Multiple applications are affected.
- The root cause cannot be identified.

## Safety

Production restarts and deployment rollbacks must follow the approved change-management process.

## Related Azure Services

- Azure App Service
- Azure Monitor
- Application Insights
- Log Analytics