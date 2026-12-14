---
article_id: "11528500924058"
title: "Why do I receive the error \"language was not recognized\" in AI agents?"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11528500924058-Why-do-I-receive-the-error-language-was-not-recognized-in-AI-agents"
updated_at: "2026-11-24T16:05:31Z"
---

# Why do I receive the error "language was not recognized" in AI agents?

## Question

In some cases, I see the error language was not recognized in AI agents. Why does this happen and how can I fix this?

## Answer

You receive this error when the AI agent can't set a language for the conversation. The AI agent stores the conversation language in the active_language session parameter. If this parameter is empty or incorrect, the AI agent can't reply in the customer's language.
The AI agent sets active_language in one of three ways:
The content of the customer's first message An integration with your CRM, such as Sunshine Conversations, or a Conversation started action The customer's language selection in the welcome message, if you configured one
Language detection runs when active_language is empty. This happens on the first message, if the AI agent didn't save the language, or if you reset the language. After the AI agent sets active_language , new messages don't override it. The value only changes if an action changes it.
For more information, see Detecting the customer’s language .
To fix this error, check how your account populated the active_language value, if at all. Review the conversation logs for an affected conversation to see which value the AI agent set. For more information, see Reviewing conversation logs for AI agents .
Then check each source in the list below:
Check the customer's first message. Did the message contain more than five words? A short first message, such as "Hola" or "Help", can prevent a correct detection. Review your conversation logs to see which first messages customers typically send. Check your CRM integration and actions. Look for any action on the Conversation started event that sets active_language , such as a Sunshine Conversations action. Verify that the action saves the value as active_language . Verify that the locale ID matches the locale ID of a language you added to the AI agent. Locale IDs are case sensitive and require an exact match, for example en-US . Verify that the CRM field the action retrieves contains a value for this customer. Check the welcome message. If your welcome message asks customers to select a language, verify that each button sets a language that you added and activated for the AI agent. Check for actions that set the language manually. If an action sets active_language , the AI agent keeps that language. It replies in that language even if the customer later writes in a different one. Update the action or add an action that changes the language when needed.
After you correct the source, start a new test conversation to confirm that the AI agent replies in the expected language.
