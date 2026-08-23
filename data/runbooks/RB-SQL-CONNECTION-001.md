# RB-SQL-CONNECTION-001 - Azure SQL Connection Failures

## Purpose

Troubleshoot connection failures between applications and Azure SQL Database.

## Trigger

This runbook is triggered when database connection failures exceed the configured threshold.

## Severity Guidelines

- P1: Connection failures >= 50
- P2: Connection failures between 30 and 49
- P3: Connection failures between 10 and 29
- P4: Connection failures below 10

## Initial Investigation

1. Confirm the connection failure alert.
2. Check Azure SQL health.
3. Review database connectivity metrics.
4. Check active connections.
5. Review application logs.
6. Check recent configuration changes.
7. Check firewall and networking configuration.

## Possible Causes

Common causes include:

- Connection pool exhaustion
- Incorrect connection configuration
- Database unavailable
- Network connectivity problems
- Firewall restrictions
- Authentication failures
- Resource exhaustion
- Application deployment issue

## Recommended Remediation

1. Verify Azure SQL availability.
2. Check connection utilization.
3. Validate application connection settings.
4. Check networking and firewall rules.
5. Review application connection-pool behavior.
6. Restart the application only if approved and appropriate.
7. Escalate persistent database issues to the database engineering team.

## Validation

After remediation:

1. Confirm new database connections succeed.
2. Verify application functionality.
3. Monitor connection failures.
4. Check database health metrics.
5. Confirm the issue does not recur.

## Escalation

Escalate if:

- Azure SQL is unavailable.
- Connection failures persist.
- Database resource limits are reached.
- Multiple applications are affected.
- A security or networking issue is suspected.

## Safety

Do not modify database configuration or firewall rules without following approved change procedures.

## Related Azure Services

- Azure SQL Database
- Azure Monitor
- Log Analytics
- Azure Networking