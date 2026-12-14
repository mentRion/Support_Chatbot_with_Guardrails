---
article_id: "11538524760474"
title: "Service Incident - October 29, 2026 - [Multiple Products] | Pod26 Multiple Products access issues in Pod26"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11538524760474-Service-Incident-October-29-2026-Multiple-Products-Pod26-Multiple-Products-access-issues-in-Pod26"
updated_at: "2026-11-23T17:05:39Z"
---

# Service Incident - October 29, 2026 - [Multiple Products] | Pod26 Multiple Products access issues in Pod26

## Summary

On October 29, 2026 from 17:39 UTC to 18:14 UTC, customers using Zendesk Support and other Zendesk products in Pod 26 experienced access failures, including the inability to access tickets and other products in the Agent Workspace.

## Root Cause Analysis

This incident was caused by an authentication configuration issue exposed by a routing change, which prevented Zendesk services in Pod 26 from communicating with one another successfully.

## Resolution

To fix this issue, we rolled back the authentication routing change to restore service and paused further deployments of the affected service to prevent the change from being reapplied.

## Remediation Items

Removed an obsolete authorization policy that caused authentication failures. Added monitoring to detect service communication failures earlier. Expanded on-call responders’ access to restore authentication routing more quickly. Improving deployment cancellation and rollback handling to avoid complications during recovery

## FOR MORE INFORMATION

For current system status information about Zendesk and specific impacts to your account, visit our system status page . If you have additional questions about this incident, contact Zendesk customer support.
