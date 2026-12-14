---
article_id: "11533588435354"
title: "Workflow: Setting up AI agent responses to typed text instead of button selections"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11533588435354-Workflow-Setting-up-AI-agent-responses-to-typed-text-instead-of-button-selections"
updated_at: "2026-11-25T17:06:20Z"
---

# Workflow: Setting up AI agent responses to typed text instead of button selections

## Introduction

Use a conditional branch in the AI agent flow to detect when an end user enters free-form text instead of selecting one of the presented button responses. Track those attempts with a custom parameter such as free_text_selected , then route the conversation based on how many attempts have occurred.
Use this workflow when your AI agent presents predefined button choices, but you want to limit how many times an end user can type a custom response before the AI agent redirects or escalates the conversation.
The workflow includes the steps below.
Step 1: Verify the prerequisites
Before you update the flow, verify that the required setup is in place:
An AI agent flow with a step that presents button options A custom parameter to track free-text attempts, such as free_text_selected A fallback path, such as escalation to an agent or transfer to another branch
After you confirm these prerequisites, update the dialogue to handle typed responses more effectively.
Step 2: Update the AI agent use case dialogue
Update the AI agent use case dialogue to detect when an end user types a response instead of selecting a button option, and route the conversation using a conditional block.
Open the AI agent flow you want to update Go to the step where the AI agent presents button responses Create or confirm a custom parameter named free_text_selected Add an action after the button response step for the Fallback outcome to update your free_text_selected parameter, then add a Conditional block below it to evaluate the parameter Configure the condition to evaluate the free_text_selected parameter Set the threshold for the number of free-text attempts you want to allow. For example, use Less than or equal to 3 to allow three typed responses before escalation. In the branch where the value is within the limit, add an AI agent message block to prompt the customer again to choose one of the available buttons In the branch where the value exceeds the limit, send the conversation to your Fallback outcome, such as escalating to an agent, transferring to another workflow branch, or providing alternate instructions and ending the conversation The completed flow looks like this: Save and test the flow to confirm the branch behaves as expected
After you save your changes, the dialogue re-prompts the end user or routes the conversation to a fallback path based on the configured attempt limit.
Step 3: Test the AI agent
Test the updated flow to ensure that the AI agent handles typed responses as expected and triggers the correct branch at the right point.
After you complete testing, confirm that the flow follows the intended retry and escalation behavior. For more information, see Testing conversation flows in AI agents .
