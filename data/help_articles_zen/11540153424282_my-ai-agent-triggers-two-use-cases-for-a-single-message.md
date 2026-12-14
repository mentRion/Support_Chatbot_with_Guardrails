---
article_id: "11540153424282"
title: "My AI agent triggers two use cases for a single message"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11540153424282-My-AI-agent-triggers-two-use-cases-for-a-single-message"
updated_at: "2026-11-24T16:05:06Z"
---

# My AI agent triggers two use cases for a single message

## Issue symptoms

A customer sends a single message that contains more than one request. For example: "I want to cancel my subscription, and can I get a refund?"
Your AI agent then performs the following actions:
Identifies more than one intent in the message Triggers two use cases, such as a use case for the request and a Knowledge reply Sends two separate responses instead of one combined response
This can make the resolution confusing for the customer.
How can I resolve this?

## Root cause

This is expected behavior for multi-intent conversations in messaging.
When the AI agent identifies multiple intents in a conversation, it performs the following steps:
Evaluates the identified intents and triggers the corresponding use cases or flows configured for those intents Identifies and runs the appropriate use case for each intent independently Updates the customer during or after each use case, depending on how that use case is configured
Each use case can have different steps that the AI agent must complete on its own. The AI agent may therefore not be able to give one summary that covers the whole conversation.

## Resolution steps

You can't turn off multi-intent handling. The following options may make the responses more consistent.

## Option 1: Add an instruction to combine responses

Create a new instruction to guide how the AI agent summarizes responses across compatible topics when it detects multiple intents. For example: 'If the customer's message includes more than one request, summarize the responses into a single reply when the topics are compatible.' Apply the instruction Test your AI agent with a message that contains both intents

## Option 2: Review use cases that only perform a Knowledge search

Review the use cases involved in the duplicate responses If a use case only performs a Knowledge search and has no other actions or steps, consider removing it. For example, this might apply to a "Subscription Cancellation Request" use case that only searches your knowledge base. The Knowledge Reply use case can then handle those requests. This may give more consistent summaries, including in conversations where the AI agent identifies multiple intents. Test your AI agent again
