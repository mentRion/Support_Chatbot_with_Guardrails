---
article_id: "11503885941402"
title: "Configuring spam and junk email filtering"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11503885941402-Configuring-spam-and-junk-email-filtering"
updated_at: "2026-12-03T00:43:06Z"
---

# Configuring spam and junk email filtering

## Introduction

Zendesk uses spam filters to identify incoming email that may be spam, junk, or otherwise risky. Admins can configure how Zendesk handles each type of identified email. This gives you more control over the balance between blocking unwanted email and allowing legitimate email that may have characteristics commonly associated with spam.
Summary: ◀ ▼
Configure spam and junk email filtering to control whether incoming emails are accepted as tickets or sent to the suspended tickets queue. Choose default, accept, or suspend for categories such as phishing, scams, spam, bulk marketing, and low-reputation senders. When an email matches multiple categories, the strictest setting applies; malware is always suspended.
Zendesk uses spam filters to identify incoming email that may be spam, junk, or otherwise
            risky. Admins can configure how Zendesk handles each type of identified email. This
            gives you more control over the balance between blocking unwanted email and allowing
            legitimate email that may have characteristics commonly associated with spam.
This article contains the following topics:
About spam and junk email filtering in Zendesk Understanding your configuration options Configure spam and junk email filtering
Related articles:
What does "Detected as spam"
                    mean? Understanding and managing suspended tickets
                        and spam

## About spam and junk email filtering in Zendesk

Zendesk uses spam filters to assess whether an incoming email looks suspicious. The
                filters consider a range of signals related to the message, its sender, and the
                email’s delivery or authentication setup. Zendesk doesn’t publish the specific
                algorithms or exact rules used, and no single characteristic necessarily means a
                message will be flagged. Depending on the assessment, a message may be placed in the
                Suspended tickets view for review.
Zendesk identifies potential spam and junk email using the following categories. An
                email can be assigned to more than one category.

## Understanding your configuration options

Initially, your account uses the Zendesk spam filter's default settings. For each
                spam category, you can override the default setting and choose to always create a
                ticket for emails in that category or suspend those emails.
The following are your options for tickets in each category:
Default : Use the Zendesk default filtering behavior for the category. Accept : Create a ticket for emails in this category. Suspend : Email in the category is sent to the suspended tickets
                    queue.
When an email matches multiple categories, Zendesk applies the strictest outcome. For
                example, if an email matches two categories and either category is set to Suspend , Zendesk suspends the email.

## Protections that always apply

Some email protections are always in place, and aren't affected by your spam
                    filtering settings:
Email containing malware or viruses is always suspended. Email from an allowlisted sender always creates a ticket for a human agent
                        (unless other authentication or suspension checks prevent it). Emails identified as potentially risky or spammy aren't handled by AI
                        agents.

## Configure spam and junk email filtering

Admins can configure the spam and junk email filtering options on the Email page in
                Admin Center.
To configure spam and junk email filtering
In Admin Center , click Channels in the sidebar, then select Talk and email > Email . In the 'Spam and junk email filtering' section at the bottom of the page, select
                    an option for each spam category: Default , Accept , or Suspend . Click Save .

## Article Q&A

Click to view
How do I configure spam and junk email filtering in Admin Center?
Go to Admin Center > Channels > Talk and email > Email. In the Spam and junk email filtering section at the bottom of the page, choose Default, Accept, or Suspend for each category, then click Save.
What are my options for handling emails in each spam category?
Choose Default to use Zendesk’s default filtering behavior, Accept to create a ticket, or Suspend to send the email to the suspended tickets queue. Categories include phishing, scam or fraud, strong or weak spam signals, marketing and bulk email, low reputation senders, and adult content.
What happens if my email matches more than one spam category?
Zendesk applies the strictest outcome. If any matching category is set to Suspend, Zendesk suspends the email.
Why might my incoming email be flagged as spam or junk?
Zendesk assesses signals related to the message, sender, and email delivery or authentication setup. It does not publish the specific algorithms or exact rules, and no single characteristic necessarily means an email will be flagged. A message may be placed in Suspended tickets for review.
Which email protections apply regardless of my spam filtering settings?
Email containing malware or viruses is always suspended. Email from an allowlisted sender creates a ticket for a human agent unless other authentication or suspension checks prevent it. Emails identified as potentially risky or spammy are not handled by AI agents.
