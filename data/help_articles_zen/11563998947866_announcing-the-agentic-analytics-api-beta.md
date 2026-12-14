---
article_id: "11563998947866"
title: "Announcing the Agentic Analytics API beta"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11563998947866-Announcing-the-Agentic-Analytics-API-beta"
updated_at: "2026-12-02T17:01:23Z"
---

# Announcing the Agentic Analytics API beta

## Introduction

We are excited to announce that the Agentic Analytics API is now available in beta, letting developers query and explore Zendesk data with agentic analytics. You can use it to build custom reports, automate recurring analysis, or bring natural language analytics into the apps and workflows your teams already use.
This announcement includes the following topics:
What is changing? Why is Zendesk making this change? What do I need to do?

## What is changing?

With the Agentic Analytics API, you can access agentic analytics capabilities through three groups of endpoints:
ArcQL: Create, run, and manage saved analytics queries, review query versions, and retrieve query results. ArcQL queries are represented as JSON objects and define a data source, the fields to return, and optional filters. Query: Run an ArcQL query without saving it, or look up distinct field values and numeric or date ranges. HyperGraph: Use the AI-powered capabilities of agentic analytics to ask questions about your data in natural language and identify notable patterns in query results.
Access and permissions are enforced on every request:
Account eligibility: API access is available to accounts with access to agentic analytics. Authentication: Requests authenticate with OAuth access tokens and run with the permissions of the authenticated user, returning only the data, saved queries, and memories they are authorized to access. Project permissions: Project access controls which saved queries a user can view or edit. Creating or archiving a saved query requires write access to its project, while all other ArcQL endpoints require read access.

## Why is Zendesk making this change?

Teams often need to bring analytics directly into the tools and workflows they already use. The Agentic Analytics API gives developers a way to retrieve query results, automate recurring analysis, and build custom reporting experiences with Zendesk data, as well as integrate HyperGraph's natural language questions and AI-generated pattern analysis into their applications.

## What do I need to do?

To get started, ensure you have an account with access to agentic analytics and generate an OAuth access token.
Keep in mind that AI-generated answers and patterns can vary between requests and may be inaccurate, so review them before relying on them. Results are always limited to the data and memories the authenticated user is permitted to access.
For more information, see Agentic Analytics API in our developer documentation .
If you have feedback or questions related to this announcement, visit our community forum where we collect and
  manage customer product feedback.
    For general assistance with your Zendesk products,
    contact Zendesk Customer Support .
