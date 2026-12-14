---
article_id: "11519443595802"
title: "Managing recurring tasks for a team member in WFM"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11519443595802-Managing-recurring-tasks-for-a-team-member-in-WFM"
updated_at: "2026-12-08T16:07:10Z"
---

# Managing recurring tasks for a team member in WFM

## Introduction

Recurring tasks let admins and managers schedule activities for individual agents in Workforce Management (WFM), such as one-on-one meetings, coaching, training, and team meetings. You can create a recurring task once and have it added automatically whenever you generate an eligible shift for the agent.
Summary: ◀ ▼
Use recurring tasks to automatically add regular activities—such as coaching, training, one-on-ones, and team meetings—to an agent’s eligible generated shifts. Set the task, time, duration, and recurrence pattern, then edit or delete it to manage future schedules. Tasks are added only when they fit within the shift; changes don’t affect tasks already on existing schedules.
Recurring tasks let admins and managers schedule activities for individual agents
      in Workforce Management (WFM), such as one-on-one meetings, coaching, training, and team
      meetings. You can create a recurring task once and have it added automatically whenever you
      generate an eligible shift for the agent.
Users with permission to edit schedules can create, view, edit,
      and delete recurring tasks.
This article contains the following topics:
Understanding recurring tasks Creating a recurring task Editing recurring tasks Deleting a recurring task
Related articles:
Generating and publishing your WFM schedule Editing your WFM schedule for an agent

## Understanding recurring tasks

A recurring task is a task configuration saved to an individual agent’s profile.
        You can add up to 50 tasks.
Use recurring tasks for activities that occur regularly and should be added
        whenever you generate an eligible shift for that agent.
Recurring tasks are added to a generated shift only when all of the following
        conditions are met:
The task is assigned to the agent. The full task duration fits within the generated shift. The recurring task doesn’t overlap another recurring task for the same
          agent. The recurrence date falls within the generated schedule.
Recurring tasks have the following behavior:
They are created for one agent at a time. The task’s start time uses the agent’s time zone configured in their location.
          See Setting up locations and shifts in Zendesk
          WFM . You can set the recurrence to repeat every specified number of days or weeks.
          For weekly recurrences, you can choose the days of the week. A recurring task is added only when its full duration fits within the
          generated shift. WFM doesn’t add recurring tasks outside a shift or create overtime for
          them. If a recurring task conflicts with an intraday task, WFM prioritizes the
          recurring task. It moves or shortens the intraday task as needed. The agent must be assigned to the selected task for the recurring task to be
          generated. Recurring tasks are applied when you generate a schedule, bulk add a shift, or
          optimize a schedule. You can’t create or save recurring tasks that overlap, fully or partially,
          with another recurring task for the same agent.
After a recurring task is added to a generated shift, it behaves like any other scheduled task . For example, you can edit, move, or
        delete that individual scheduled task without changing the recurring task configuration.
Changes made to a scheduled task instance apply only to that instance. To change
        future generated tasks, edit or delete the recurring task in the agent’s profile.

## Creating a recurring task

The Recurring tasks management section on an agent’s Scheduling tab lists the
        recurring tasks configured for that team member. You can also create new recurring
        tasks.
To create a recurring task
In Workforce management , click People in the sidebar, then select Team members . Click the team member for whom you want to create a recurring task. Click the Scheduling tab. A list of recurring tasks configured for the team member appears. Click Add recurring task . In Task , select the task to schedule. Set the Start time and Duration . In Recurrent every , enter the recurrence interval and select days or weeks. If
            you select Weeks , also choose the applicable weekdays under On
              days Set the Recurrence start date and Recurrence end date . (Optional) Enter a Note. Click Add recurring task .
The task is added the next time you generate an eligible shift for the agent. See Generating the schedule .

## Editing recurring tasks for an agent

Edit a recurring task when you need to change its task, start time, duration,
        recurrence dates, frequency, days, or note. Changes apply the next time you generate an
        eligible shift for the agent.
Tasks that have already been generated remain unchanged. To change an existing
        scheduled task, edit the scheduled task directly. See Editing your WFM schedule for an agent .
To edit a recurring task
In Workforce management , click People in the sidebar, then select Team members . Click the team member whose recurring task you want to edit. Click the Scheduling tab. In the Recurring tasks section, click the options menu ( ) next to the task, then select Edit . Update the task settings. Click Save recurring task .
If the updated recurrence overlaps another recurring task for the same agent, WFM
        prevents you from saving the changes. Update the task’s time, duration, or recurrence
        pattern to remove the overlap.
Generate the agent’s eligible shifts to apply the updated recurrence to future
        scheduled tasks. See Generating the schedule .

## Deleting a recurring task

Delete a recurring task when the agent no longer needs that activity added
        automatically to future generated shifts.
Deleting a recurring task is permanent and removes its configuration from the
        agent’s profile. It doesn’t remove task instances already present in existing schedules. To
        remove an existing instance, delete the scheduled task from the schedule. See Editing your WFM schedule for an agent .
To delete a recurring task
In Workforce management , click People in the sidebar, then select Team members . Click the team member whose recurring task you want to delete. Click the Scheduling tab. In the Recurring tasks section, click the options menu ( ) next to the task, then select Delete . Click Delete recurring task .
The task is no longer added when you generate future shifts for the agent.

## Article Q&A

Click to view
How do I create a recurring task for an agent, and what scheduling options can I set?
In Workforce Management, go to People > Team members, select the agent, and open the Scheduling tab. Click Add recurring task, select the task, set its start time and duration, choose a recurrence interval in days or weeks (and weekdays for a weekly recurrence), set the start and end dates, optionally add a note, then click Add recurring task. The start time uses the agent’s configured location time zone. You need permission to edit schedules, and you can configure up to 50 recurring tasks per agent.
Why isn't my recurring task appearing on an agent's generated shift?
The task is added only if it’s assigned to the agent, its full duration fits within the shift, its recurrence date is within the generated schedule, and it doesn’t overlap another recurring task for that agent. WFM won’t add it outside the shift or create overtime. Recurring tasks are applied when you generate a schedule, bulk add a shift, or optimize a schedule.
How do I change a recurring task, and will the change update tasks already on the schedule?
On the agent’s Scheduling tab, use the options menu next to the recurring task and select Edit. Update the settings and click Save recurring task. The change applies when you next generate eligible shifts; tasks already generated remain unchanged. Edit an existing scheduled task directly to change that instance.
Why can't I save changes to a recurring task?
WFM prevents you from saving a recurring task that overlaps fully or partially with another recurring task for the same agent. Change the task’s time, duration, or recurrence pattern to remove the overlap.
If I delete a recurring task, will it remove task instances already on the schedule?
Deleting the recurring task permanently removes its configuration from the agent’s profile, so it won’t be added to future generated shifts. It doesn’t remove instances already in existing schedules; delete those scheduled tasks directly.
