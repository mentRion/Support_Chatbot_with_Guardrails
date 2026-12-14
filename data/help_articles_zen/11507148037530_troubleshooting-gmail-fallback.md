---
article_id: "11507148037530"
title: "Troubleshooting Gmail fallback"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11507148037530-Troubleshooting-Gmail-fallback"
updated_at: "2026-11-24T16:05:09Z"
---

# Troubleshooting Gmail fallback

## Introduction

In this article, you'll learn how to troubleshoot the Gmail fallback when Gmail can't send an outgoing ticket notification. Fallback is an attempt to send the message through Zendesk's email infrastructure, not a guarantee of delivery, so this article also covers what to check if a recipient still doesn't receive the email.
The guide includes the topics below.
Check whether the Gmail connection is active. If it has disconnected, follow the steps in Managing Gmail connections. If you see an invalid OAuth credentials error or cannot find Reconnect, see I can't reconnect my support address through the Gmail connector in Zendesk Support .
Review the About Google sending limits section. If you use a domain your organization owns, check whether its SPF record authorizes Zendesk to send.
For an address at a domain your organization owns, GC-901 can appear if the domain’s SPF record is invalid or does not authorize Zendesk to send email. In that case, fallback is not attempted. Ask your domain administrator to review Allowing Zendesk to send email on behalf of your email domain for SPF setup . If Admin Center also shows an SPF, DNS, or TXT record error, see Troubleshooting email error messages on forwarding, SPF, DNS, and TXT records for error-specific steps.
If Gmail cannot send a notification while fallback is off, or if a fallback attempt fails, agents see a delivery error on the affected ticket. In Agent Workspace, check below the ticket comment in the conversation log or open the ticket events log. If a warning icon appears next to a recipient, select it for details. Review the error and the recipient address or receiving-server policy as appropriate.
Even when fallback is attempted, the recipient’s mail server may reject the message or place it in spam. Ask the recipient to check their spam folder or contact their email administrator. For more recipient-side checks, see Troubleshooting email deliverability under “Verify delivery status with the recipient.”
To test that incoming email creates tickets and a public reply reaches your test address, see Testing your email setup . This checks general email delivery; it does not confirm that fallback was used.
Admins can check the current email delivery status for each recipient of a known ticket with the Email Notifications API . If Zendesk mail servers try to send a fallback message and it fails, the status may show an SMTP code instead of a Gmail Connector code. That code describes the mail-server delivery attempt, not the original Gmail problem.
Fallback does not guarantee delivery, and a later status may replace the fallback-attempt status.
