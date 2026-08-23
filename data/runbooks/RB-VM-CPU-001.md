# RB-VM-CPU-001 - High CPU Utilization on Azure VM

## Purpose

Troubleshoot and resolve high CPU utilization on an Azure Virtual Machine.

## Trigger

This runbook is triggered when CPU utilization exceeds 90% for a sustained period.

## Severity Guidelines

- P1: CPU >= 95%
- P2: CPU between 90% and 94%
- P3: CPU between 80% and 89%
- P4: CPU below 80%

## Initial Investigation

1. Confirm the CPU alert in Azure Monitor.
2. Check the duration of the CPU spike.
3. Review recent CPU utilization metrics.
4. Identify the processes consuming the most CPU.
5. Review recent application or system changes.
6. Check system and application logs for errors.

## Azure Investigation

Review the following:

- Azure Monitor CPU metrics
- Log Analytics logs
- VM availability
- Application performance
- Recent deployments
- Recent configuration changes

## Possible Causes

Common causes include:

- Application process consuming excessive CPU
- Memory pressure causing excessive processing
- Recent application deployment
- Scheduled background job
- Unexpected traffic increase
- Malware or unauthorized process
- Application configuration issue

## Recommended Remediation

If a known application process is consuming excessive CPU:

1. Identify the affected process.
2. Confirm that the process is safe to restart.
3. Follow the applicable application restart procedure.
4. Restart the application service if approved.
5. Monitor CPU utilization after remediation.

## Validation

After remediation:

1. Confirm CPU utilization drops below 80%.
2. Confirm the VM remains available.
3. Confirm the application is responding normally.
4. Check Azure Monitor for recurring alerts.
5. Monitor the resource for at least 10 minutes.

## Escalation

Escalate to the appropriate engineering team if:

- CPU remains above 90% after remediation.
- The root cause cannot be identified.
- Multiple production systems are affected.
- The issue appears related to a recent deployment.
- The issue indicates a possible security incident.

## Safety

Do not terminate processes or restart production services without following the approved change and incident management procedure.

## Related Azure Services

- Azure Virtual Machines
- Azure Monitor
- Log Analytics
- Azure Automation