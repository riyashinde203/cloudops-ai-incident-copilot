# RB-DISK-SPACE-001 - High Disk Utilization on Azure VM

## Purpose

Troubleshoot and resolve high disk utilization on an Azure Virtual Machine.

## Trigger

This runbook is triggered when disk utilization exceeds 90%.

## Severity Guidelines

- P1: Disk >= 95%
- P2: Disk between 90% and 94%
- P3: Disk between 80% and 89%
- P4: Disk below 80%

## Initial Investigation

1. Confirm the disk utilization alert in Azure Monitor.
2. Identify the affected disk and mount point.
3. Determine which files or directories are consuming space.
4. Check recent deployments or file-generation activity.
5. Review application and system logs.
6. Check whether temporary files or old logs are consuming excessive space.

## Possible Causes

Common causes include:

- Application logs growing unexpectedly
- Temporary files
- Large application-generated files
- Backup files
- Crash dumps
- Insufficient disk capacity
- Log rotation failure

## Recommended Remediation

1. Identify the source of disk consumption.
2. Remove only approved temporary or obsolete files.
3. Archive logs according to the organization's retention policy.
4. Verify that log rotation is working.
5. Expand the disk if additional capacity is required.

## Validation

After remediation:

1. Confirm disk utilization is below 80%.
2. Confirm the VM remains healthy.
3. Confirm applications are functioning normally.
4. Verify that important files were not removed.
5. Monitor disk utilization for recurring growth.

## Escalation

Escalate if:

- Disk usage continues increasing.
- Critical application files are affected.
- The disk cannot be safely cleaned.
- Additional capacity is required.
- The issue affects multiple production systems.

## Safety

Never delete production data without following the approved change and data-retention procedures.

## Related Azure Services

- Azure Virtual Machines
- Azure Monitor
- Log Analytics
- Azure Storage