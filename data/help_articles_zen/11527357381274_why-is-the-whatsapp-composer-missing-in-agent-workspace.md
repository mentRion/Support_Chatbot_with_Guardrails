---
article_id: "11527357381274"
title: "Why is the WhatsApp composer missing in Agent Workspace?"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11527357381274-Why-is-the-WhatsApp-composer-missing-in-Agent-Workspace"
updated_at: "2026-11-24T16:05:42Z"
---

# Why is the WhatsApp composer missing in Agent Workspace?

## Question

Why doesn't the WhatsApp composer appear in Agent Workspace on a WhatsApp messaging ticket, and why can only some agents see options such as Internal note or other non-WhatsApp channels?

## Answer

A common reason is that the agent doesn't have the required Chat access or Chat role to participate in messaging conversations.
In Agent Workspace, the WhatsApp messaging composer appears only when an agent has permission to work messaging conversations. If an agent doesn't have active Chat access, the WhatsApp composer doesn't appear on the ticket. As a result:
WhatsApp may not appear as a selectable reply channel The template selection experience doesn't appear The agent may see only options such as Internal note or other non-messaging reply options
This behavior can be confusing because the WhatsApp channel may appear missing, but agent access causes the issue rather than a template-sync or ticket-channel problem.
When this applies
This explanation is relevant when all or most of the following are true:
The ticket is a WhatsApp or messaging ticket Admin Center displays approved or active WhatsApp templates The customer expects template sending to remain available outside the 24-hour session window Some agents can see the WhatsApp composer, but other agents can't The affected agent can make public comments, but WhatsApp still isn't available in the composer
Why templates are also missing
WhatsApp templates depend on the WhatsApp composer experience. If the composer doesn't appear for the agent, the template option is also unavailable.
Expected product behavior
If an agent lacks the required Chat access, the product may omit the WhatsApp composer entirely rather than showing WhatsApp in a deactivated state. In that case, the absence of the WhatsApp option is expected behavior for that agent.
Example symptom pattern
Agent A does not have Chat access → WhatsApp composer is missing Agent B does have Chat access → WhatsApp composer and template option are visible
How to verify and resolve
Identify the agents who must reply to WhatsApp conversations, and confirm that those agents have the required Chat role or access.
To check whether the affected agent has the required messaging-related access:
Open the agent's profile or settings in Admin Center Confirm that the agent has the appropriate Chat Agent role Confirm that the agent has active Chat access Test the same WhatsApp ticket using an agent who has Chat access If WhatsApp appears for the agent with Chat access but not for the affected agent, this strongly indicates an agent-access issue rather than a WhatsApp template availability issue
Additional resources
Giving agents access to messaging channels Getting started with social messaging Understanding default roles for live chat and messaging About conversational support with messaging
