---
article_id: "11538186344602"
title: "Service Incident - November 12, 2026 - Zendesk Support | All Pods - Delayed or failed inbound and outbound email through Microsoft Exchange Connector"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11538186344602-Service-Incident-November-12-2026-Zendesk-Support-All-Pods-Delayed-or-failed-inbound-and-outbound-email-through-Microsoft-Exchange-Connector"
updated_at: "2026-11-19T21:18:53Z"
---

# Service Incident - November 12, 2026 - Zendesk Support | All Pods - Delayed or failed inbound and outbound email through Microsoft Exchange Connector

## Summary

From November 12, 2026 at 18:15 UTC to November 13, 2026 at 16:00 UTC, Zendesk Support customers using the Microsoft Exchange Connector across all pods experienced delayed or failed inbound and outbound email, disrupting ticket creation and email conversations with their customers. Delayed inbound processing could also cause ticket comments to appear out of order.

## Timeline

November 12, 2026, 19:10 UTC | 11:10 AM PST:
We are aware of an issue with the Zendesk Microsoft Exchange Connector impacting both inbound and outbound mail delivery. We are following the matter closely with Microsoft and will provide an update as soon as one is available.
November 13, 2026, 01:17 UTC | 5:17 PM PST:
We’re continuing to coordinate with Microsoft on the issue affecting inbound and outbound mail delivery through the Zendesk Microsoft Exchange Connector. Microsoft is still working to resolve the issue on their end. We’re monitoring progress and will share another update when we have more information.
November 13, 2026, 06:30 UTC | 10:30 PM PST:
Inbound and outbound mail delivery through the Zendesk Microsoft Exchange Connector continues to be disrupted. Microsoft has also declared an incident and is working to restore service. We’re closely monitoring progress but don’t yet have a confirmed recovery time. We’ll share another update when more information is available.
November 13, 2026, 13:14 UTC | 5:14 AM PST:
Microsoft continues to make progress restoring services across affected regions. We’re closely monitoring recovery, but a confirmed restoration time is not yet available. We’ll share another update as soon as more information is available.
November 13, 2026, 15:02 UTC | 7:02 AM PST:
Microsoft have reported significant progress on this issue, and we can tell we are also gradually recovering based on the observed error rate. We are preparing to re-send outbound mail that was queued during this incident. Inbound mail has been continuously automatically retried, and we are monitoring the success rate of mail ticket creation. Due to the inbound mail delays, this may result in ticket comments appearing out of order.
November 13, 2026, 17:24 UTC | 9:24 AM PST:
We are still monitoring recovery and keeping a close watch at Microsoft’s progress towards full resolution of this incident. We are progressing on our own recovery and are still backfilling delayed outbound mail. We will provide an update when this is complete.
November 13, 2026, 19:37 UTC | 11:37 AM PST:
We are happy to report that we have completed our backfill and have fully recovered from the issue affecting incoming and outbound email delivery using the Microsoft Exchange Connector. Thank you for your patience as we worked to resolve this issue and restore functionality.

## Root Cause Analysis

This incident was caused by a Microsoft service disruption in which the process used to establish secure connections became overwhelmed, causing affected Microsoft servers to stop responding. This prevented the Zendesk Microsoft Exchange Connector from reliably processing inbound and outbound email, resulting in delayed or failed email delivery for customers using the connector.

## Resolution

To fix this issue, Microsoft restored the affected services, allowing the Zendesk Microsoft Exchange Connector to resume processing email. Inbound email was automatically retried, and we reprocessed failed outbound email, completed the backfill, and performed delivery spot checks to confirm recovery.

## Remediation Items

Update the email recovery script to process delayed outbound email in parallel, reducing recovery time. Create a runbook documenting how to identify and recover failed email delivery. Improve failed-email notifications so customers can identify delivery failures and take recovery action.

## FOR MORE INFORMATION

For current system status information about Zendesk and specific impacts to your account, visit our system status page . If you have additional questions about this incident, contact Zendesk customer support.
