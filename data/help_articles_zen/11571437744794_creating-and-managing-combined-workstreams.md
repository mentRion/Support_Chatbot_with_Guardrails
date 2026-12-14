---
article_id: "11571437744794"
title: "Creating and managing combined workstreams"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11571437744794-Creating-and-managing-combined-workstreams"
updated_at: "2026-12-08T16:06:57Z"
---

# Creating and managing combined workstreams

## Introduction

Combined workstreams allow admins and users with permission to schedule multiple workstreams at the same time and ensureadherenceis properly tracked, regardless of whichworkstreamthe agent is working in.
Summary: ◀ ▼
Create combined workstreams to schedule agents across multiple workstreams and track adherence. Use strict assignment to limit eligibility to agents assigned to every included workstream, and enable combined-workstream scheduling to prioritize these combinations when generating schedules. Individual workstreams outside combinations remain eligible, and existing schedules are unchanged.
Combined workstreams allow admins and users with permission to schedule multiple
      workstreams at the same time and ensure adherence is properly tracked, regardless of which workstream the agent is working in.
When generating schedules, the algorithm determines whether to schedule an agent
      for a single workstream or a combined workstream during each period to allocate resources
      efficiently.
When you activate the Schedule combined workstreams
        setting , the algorithm prioritizes combined workstreams. It then considers individual
      workstreams that aren’t part of a combined workstream. General tasks and workstreams defined
      in your intraday variants are still scheduled as defined in your location shifts .
Creating combined workstreams Using strict mode for combined workstream
            agent assignment Activating combined workstreams
Related articles
Creating Zendesk WFM workstreams Managing workstreams

## Creating combined workstreams

Combined workstreams are indicated by the combined icon ( ) under All workstreams.
To create a combined workstream
In Workforce management , click Settings in the sidebar, then select Workstreams . Click the plus sign ( + ) icon and select Combined workstream. Enter a name for the combined workstream. Select the Workstreams you want to combine. (Optional) Enter a Description for the combined workstream. Choose a color for the workstream or add a custom color by clicking the palette icon
            ( ). The color you select is used in the forecast
            visualization. Click Save .

## Using strict mode for combined workstream agent assignment

When you create a combined workstream, it inherits all agents from its child
        workstreams by default. These agents are automatically assigned to the combined
        workstream.
Strict mode limits scheduling for a combined workstream to agents assigned to
        every individual workstream in that combination. Use it when agents should be scheduled for
        a combined workstream only if they’re assigned to all of its workstreams.
To enable strict mode for a combined workstream
In Workforce management , click Settings in the sidebar, then select Workstreams . Open the combined workstream you want to update. Under Agent assignment, select Strict assignment. The list updates to show only
            agents assigned to every workstream in the combination. Click Save .

## Activating combined workstreams

To use only combined workstreams, activate the Schedule combined workstreams
        setting.
Instead of the default behavior where the algorithm decides whether it’s best to
        schedule a user for a single workstream or a combined workstream when creating a schedule,
        it will consider only combined workstreams and any individual workstreams that aren't part
        of any combined workstream afterward.
To activate the Schedule combined workstreams setting
In Workforce management , click Settings in the sidebar, then select Workstreams . Click the Scheduling settings icon next to All workstreams. Select Schedule combined workstreams . Click Save . The scheduling algorithm starts using only combined workstreams
            when creating a schedule. It will consider any individual workstreams that are not part
            of any combined workstream afterwards. Existing schedules are not affected by these
            changes.

## Article Q&A

Click to view
How do I create a combined workstream in Workforce Management?
Go to Settings > Workstreams, click +, and select Combined workstream. Enter a name, select the workstreams to combine, and optionally add a description and choose a color. The color appears in the forecast visualization. Click Save.
How can I restrict a combined workstream to agents assigned to every workstream in the combination?
Open the combined workstream under Settings > Workstreams. Under Agent assignment, select Strict assignment. The agent list then shows only people assigned to every workstream in the combination. Click Save to apply the change.
What happens when I turn on Schedule combined workstreams?
In Settings > Workstreams, open Scheduling settings next to All workstreams, select Schedule combined workstreams, and click Save. When creating schedules, the algorithm uses combined workstreams first, then individual workstreams that are not part of a combined workstream. General tasks and workstreams in intraday variants continue to be scheduled as defined in location shifts. Existing schedules are not affected.
Where can I see how many people are scheduled for combined workstreams?
You can see the exact number in the Schedule staffing panels.
