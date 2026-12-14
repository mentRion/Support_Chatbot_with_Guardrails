---
article_id: "11526622638106"
title: "Service Incident - November 16, 2026 - Zendesk Support | Pod 29 - Unable to load tickets and messaging triggers not running"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11526622638106-Service-Incident-November-16-2026-Zendesk-Support-Pod-29-Unable-to-load-tickets-and-messaging-triggers-not-running"
updated_at: "2026-11-19T17:06:37Z"
---

# Service Incident - November 16, 2026 - Zendesk Support | Pod 29 - Unable to load tickets and messaging triggers not running

## Summary

On November 16, 2026 from 20:48 UTC to 21:04 UTC, Zendesk Support customers on Pod 29 experienced an inability to load tickets, preventing them from viewing and working on affected tickets. Messaging triggers also stopped running during the disruption, which may have prevented some automated workflows from completing; the full workflow impact remains under investigation.

## Timeline

Some customers on Pod 29 were unable to load tickets in Zendesk Support between 20:50-21:06 UTC, preventing them from viewing and working on affected tickets. This service has since recovered.
Mon, Nov 16, 2026, 11:14 PM UTC | 4:14 PM PST
Ticket loading in Zendesk Support has recovered for customers on Pod 29. We have also received reports that messaging triggers did not run during the disruption, which may have prevented automated workflows from completing. Impact remains mitigated and the root cause has been identified.

## Root Cause Analysis

This incident was caused by a deployment issue that unexpectedly changed how internal service requests were routed. An outdated authorization policy blocked those requests, preventing customers on Pod 29 from loading tickets in Zendesk Support and causing messaging triggers to stop running.

## Resolution

To fix this issue, we reverted the unintended traffic-routing change, restoring ticket loading and messaging trigger processing on Pod 29. We also removed outdated authorization policies across all pods to address the underlying configuration issue.

## Remediation Items

Improve validation of authorization settings. Review affected automated workflows and assess recovery options.

## FOR MORE INFORMATION

For current system status information about Zendesk and specific impacts to your account, visit our system status page . If you have additional questions about this incident, contact Zendesk customer support.
