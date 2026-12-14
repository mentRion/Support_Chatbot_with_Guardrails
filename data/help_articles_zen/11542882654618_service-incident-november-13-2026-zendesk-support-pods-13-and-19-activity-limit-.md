---
article_id: "11542882654618"
title: "Service Incident - November 13, 2026 - Zendesk Support | Pods 13 and 19 - Activity-limit notifications"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11542882654618-Service-Incident-November-13-2026-Zendesk-Support-Pods-13-and-19-Activity-limit-notifications"
updated_at: "2026-11-20T17:02:37Z"
---

# Service Incident - November 13, 2026 - Zendesk Support | Pods 13 and 19 - Activity-limit notifications

## Summary

On November 13, 2026, from approximately 18:21 UTC to 18:42 UTC, a subset of Zendesk Support customers on Pods 13 and 19 received HTTP 429 errors and “Access temporarily restricted” notifications while updating tickets.

## Timeline

November 13, 2026 19:21 UTC | November 13, 2026 11:21 PT
We are investigating reports of 429 errors and growler notifications stating “Access temporarily restricted. You’ve reached your activity limit. Try again later.” Our engineers are looking to identify the root cause and mitigate any impact. If possible, please capture a HAR file to aid in our investigation.
November 13, 2026 20:04 UTC | November 13, 2026 12:04 PT
We have recovered from the spike of traffic that temporarily caused some customers to receive 429 errors and growler notifications stating “Access temporarily restricted. You’ve reached your activity limit. Try again later.” We are monitoring to ensure stability, and we will provide another update when we have reached full resolution.
November 13, 2026 20:11 UTC | November 13, 2026 12:11 PT
We are happy to report that we have resolved the issue causing a subset of customers to receive 429 errors and growler notifications stating “Access temporarily restricted. You’ve reached your activity limit. Try again later.” Thank you for your patience during our investigation.

## Root Cause Analysis

This incident was caused by a planned traffic-routing change that increased traffic to a new routing layer faster than sufficient capacity became available. The resulting traffic exceeded the layer’s per-instance rate limit, causing some requests to receive HTTP 429 responses.

## Resolution

The service automatically added capacity in response to the increased traffic, after which error rates returned to normal. We monitored the service to confirm stability and subsequently completed the remaining traffic transition using additional capacity without recurrence.

## Remediation Items

Updated the traffic-transition procedure to add and verify sufficient capacity before increasing traffic. Improved retry handling for temporary rate-limit responses. Validated the revised procedure during the subsequent traffic transition.

## FOR MORE INFORMATION

For current system status information about Zendesk and specific impacts to your account, visit our system status page . If you have additional questions about this incident, contact Zendesk customer support.
