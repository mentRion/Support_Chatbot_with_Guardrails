---
article_id: "11555600953242"
title: "Service Incident - October 28, 2026 -  Forethought AI Agents  |  Pod 20  - Dashboard authentication outage"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11555600953242-Service-Incident-October-28-2026-Forethought-AI-Agents-Pod-20-Dashboard-authentication-outage"
updated_at: "2026-11-23T21:00:59Z"
---

# Service Incident - October 28, 2026 -  Forethought AI Agents  |  Pod 20  - Dashboard authentication outage

## Summary

On October 28, 2026, from 15:10 UTC to 16:54 UTC, some Forethought AI Agents customers on Pod 20 were unable to sign in to their dashboards. Affected users received the message, “PreAuthentication failed with error There was an error retrieving user information.” No data loss was observed.

## Timeline

October 29, 2026 17:38 UTC | October 29, 2026 10:38 PT
On October 28th, 2026 between 15:10 and 16:54 UTC some customers were unable to access their Forethought dashboards. An error message, "PreAuthentication failed with error There was an error retrieving user information" was presented when some agents attempted to log in. We do not observe any lasting impact after 2026-10-28 16:54 UTC when corrective action was taken, nor do we expect any reoccurrence for this issue. A post mortem will be shared in Service Notifications once we have completed our internal root cause analysis. Thank you for your understanding and our apologies for the inconvenience this caused as well as our delayed notification of this incident.

## Root Cause Analysis

This incident was caused by a missing readiness configuration in the service supporting Forethought Dashboard sign-in. During a deployment, existing servers were shut down before the load balancer registered their replacements as healthy. As a result, sign-in requests were directed to servers that were no longer available, preventing some customers from accessing their dashboards.

## Resolution

A subsequent deployment refreshed the load-balancer targets, restoring dashboard sign-in. We then added a readiness configuration to coordinate server replacement with load-balancer target health. Testing showed that this change prevented the load balancer from losing all healthy targets during deployments.

## Remediation Items

Updated the deployment configuration to help keep dashboard sign-in available while servers are being replaced. Tested the updated configuration to confirm that healthy servers remain available during deployments.

## FOR MORE INFORMATION

For current system status information about Zendesk and specific impacts to your account, visit our system status page . If you have additional questions about this incident, contact Zendesk customer support.
