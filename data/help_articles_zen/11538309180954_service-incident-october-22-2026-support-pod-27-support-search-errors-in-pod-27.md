---
article_id: "11538309180954"
title: "Service Incident - October 22, 2026 - Support | Pod 27 - Support Search errors in Pod 27"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11538309180954-Service-Incident-October-22-2026-Support-Pod-27-Support-Search-errors-in-Pod-27"
updated_at: "2026-11-23T17:05:39Z"
---

# Service Incident - October 22, 2026 - Support | Pod 27 - Support Search errors in Pod 27

## Summary

Between 14:07 UTC and 16:10 UTC on 22 October 2026, Zendesk Support customers on Pod 27 experienced search timeouts and intermittent errors. The issue affected ticket field updates, user and organization search results, and other Zendesk Support functionality that depends on Search. As a result, some actions may have failed, taken longer than expected, or required users to retry.

## Timeline

October 22, 2026 15:14 UTC | 8:14 PT We are aware of an issue affecting Support Search functionality on Pod 27, and our team is actively investigating. We will provide further updates shortly.
October 22, 2026 15:26 UTC | 8:26 PT
Our team is working on reverting a recent change which appears to be responsible for Support Search issues on Pod 27, causing issues with ticket field changes, user and organization results, and a number of other features that rely on Search. We will continue to post updates as the investigation progresses.

## Root Cause Analysis

This incident was caused by a recent update which caused our search infrastructure to reach its maximum capacity. This caused request delays and timeouts on a number of services which rely on search functionality.

## Resolution

To fix this issue, we rolled back the update.

## Remediation Items

Improve visibility into search delays and enable urgent alerts to improve response times when systems become overloaded. Adjust how the application handles slow requests to help prevent them from disrupting other activity. Explore more precise ways to introduce similar changes to selected groups of customers and reduce disruption.

## FOR MORE INFORMATION

For current system status information about Zendesk and specific impacts to your account, visit our system status page . If you have additional questions about this incident, contact Zendesk customer support.
