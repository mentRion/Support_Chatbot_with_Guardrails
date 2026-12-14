---
article_id: "11506247363354"
title: "What options do I have to review when agents sign in or out?"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11506247363354-What-options-do-I-have-to-review-when-agents-sign-in-or-out"
updated_at: "2026-11-17T16:08:15Z"
---

# What options do I have to review when agents sign in or out?

## Question

What options do I have to review when agents sign in or out of Zendesk Support?

## Answer

There are a few options depending on your plan and add-ons that can help track agent session and activity data.
Option 1: Audit Log (Suite and Support Enterprise plans)
The audit log captures agent sign-in timestamps. While it does not record sign-out times, it can help you confirm when an agent last signed in.
To view agent sign-in activity in the audit log:
In Admin Center , click Account in the sidebar, then select Logs > Audit log Set the Activity type filter to Signed in Under Item > Type , select Team member Optionally, use the Names field to filter results for a specific agent
For more information, see How can I check agent sign-in timestamps?
Option 2: Access Log ( Advanced Data Privacy and Protection add-on required)
The access log records agent activity such as tickets viewed, user profiles accessed, and searches performed within the last 90 days. While it does not log explicit sign-out events, it can help identify when an agent last had activity in the account.
To view the access log:
In Admin Center , click Account in the sidebar, then select Logs > Access log Use the Actor field to filter by a specific agent's name or email address Use the Start date and End date filters to narrow the time range
For more information, see Using the access log to monitor agent activity .
Option 3: workforce management (WFM add-on)
If your account has the workforce management add-on, the Agent Attendance page provides more detailed session and attendance reporting, which may better meet your needs for tracking agent activity over time.
For more information, see About the Agent attendance page .
Option 4: Omnichannel agent state dataset in Analytics
You can also use the Omnichannel - Agent state dataset or Omnichannel - Agent state daily dataset in Analytics, formerly Explore, to report on agent states.
This dataset provides timestamped event information, including when agents enter and leave states such as Online and Offline. You can use these state start and end times to report on agent availability.
Analytics results may not accurately reflect an agent's sign-out time if the agent closes the browser or leaves the workspace without explicitly signing out. In that case, the agent may continue to appear as online for that period. For the most accurate reporting, remind agents to manually sign out at the end of their shifts.
For more information, see Explore recipe: Reporting on agent state .
