---
article_id: "11521269322010"
title: "(Forethought) Installing and using the Forethought AI Studio CLI"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11521269322010--Forethought-Installing-and-using-the-Forethought-AI-Studio-CLI"
updated_at: "2026-12-09T16:28:36Z"
---

# (Forethought) Installing and using the Forethought AI Studio CLI

## Introduction

The AI Studio CLI (aistudio) lets organization admins use AI Studio from a terminal. Admins can ask questions about support data, continue earlier conversations, and review and approve the changes AI Studio proposes. It also works with coding agents such as Claude Code, Codex, and ChatGPT.
Summary: ◀ ▼
Use the AI Studio CLI to ask questions about support data, continue conversations, and review proposed changes from your terminal. Organization admins can also connect it to coding agents such as Claude Code, Codex, and ChatGPT. Changes require your approval unless you enable automatic approval; AI Studio must be enabled for your organization.
The AI Studio CLI ( aistudio ) lets organization admins use AI Studio from a terminal.
            Admins can ask questions about support data, continue earlier conversations, and review
            and approve the changes AI Studio proposes. It also works with coding agents such as
            Claude Code, Codex, and ChatGPT.
This article includes the following topics:
Before you start Installing the Forethought AI Studio CLI Signing in Using the Forethought AI Studio CLI Using from a coding agent Updating the CLI Signing out and uninstalling Troubleshooting

## Before you start

Before installing the Forethought AI Studio CLI, make sure that:
You are an admin of your Forethought organization, and AI Studio is enabled for the organization. The Install CLI button is enabled for your organization. If you do not see it, ask your Forethought contact to enable it. Your computer runs macOS on Apple silicon, or Linux on x86_64 or arm64.

## Installing the Forethought AI Studio CLI

In the Forethought dashboard, click AI Studio . Click Install CLI and copy the code. Paste the code into a terminal window When asked to install the AI Studio skill, type y to
                        agree. When asked to sign in, type y to agree. When asked, enter your Forethought dashboard name. For example, if
                    your URL is acme.forethought.app, enter acme . Your dashboard will open in a
                        browser window. In the terminal window, run aistudio --version to confirm the
                        installation.

## Signing in

To sign into the CLI
In a terminal window, enter or paste aistudio login . When the dashboard’s CLI sign-in page opens, you can sign in as
                            you normally do, and select Approve . If asked for your workspace in the terminal window, use the
                            first part of your dashboard address. For example, if your workspace is acme.forethought.app ,enter acme . Confirm you signed in successfully by entering aistudio whoami .
                            The CLI renews your session on its own, so you only need to sign in
                            again about every 30 days.

## Approving changes

When AI Studio wants to make a change, it pauses and shows you a plan
                    or confirmation first. Nothing happens until you approve it. In the chat, press
                    Enter on an empty prompt to approve a plan. With aistudio ask , you're prompted;
                    in a script it stops with exit code 3, and --yes auto-approves everything.
Changes are turned on per organization. If yours isn't enabled, AI
                    Studio answers questions but never proposes changes.

## Using from a coding agent

To use the CLI from a coding agent
In a terminal window, enter or paste aistudio skills install . This adds an Agent Skill for Claude Code, Codex, ChatGPT (desktop
                        and Work), Cursor, opencode, Gemini CLI, and pi. Ask your agent in plain language, for example: "Using
                            Forethought AI Studio, which of our Solve agents performs worst and how
                            do I improve it?" The agent passes AI Studio's questions and approval requests to you and
                can't sign in for you. We recommend keeping login , --yes , and approvals
                ("Approved.", "Confirmed.") on your agent's approval prompt, not on its allow
                list.

## Updating the CLI

The CLI updates itself in the background after commands like ask, and shows a notice
                in the chat and at login. To update immediately, run aistudio update .

## Signing out and uninstalling

To sign out of the CLI
In a terminal window, enter aistudio logout to remove your session ( --all for
                    every profile).
To uninstall the CLI
In a terminal window, run aistudio logout --all Delete ~/.local/bin/aistudio and ~/.local/share/forethought-ai-studio-cli . To remove local history, delete the aistudio folder in your config
                        directory ( ~/Library/Application Support/aistudio on macOS, ~/.config/aistudio on Linux).

## Article Q&A

Click to view
What do I need before I can install the AI Studio CLI?
You must be an organization admin, AI Studio must be enabled, and the Install CLI button must be enabled for your organization. Your computer must run macOS on Apple silicon or Linux on x86_64 or arm64. If you don’t see the Install CLI button, ask your Forethought contact to enable it.
How do I install and sign in to the AI Studio CLI?
In the Forethought dashboard, open AI Studio, select Install CLI, and paste the copied command into a terminal. Agree to install the skill and sign in, then enter the first part of your dashboard URL when prompted. Confirm installation with `aistudio --version`. To sign in later, run `aistudio login`, sign in on the dashboard page, select Approve, and verify with `aistudio whoami`. The CLI renews your session automatically; you generally need to sign in again about every 30 days.
How do I continue or review a conversation in the CLI?
Run `aistudio threads` to list recent conversations, or `aistudio resume ` to reopen one in chat. To continue a conversation with a question, use `aistudio ask "…" --thread-id `. The thread ID appears as `thread:` when a run starts.
How do I control changes proposed by AI Studio, including when I use a coding agent?
AI Studio pauses to show a plan or confirmation, and nothing happens until you approve. In chat, press Enter on an empty prompt to approve a plan; with `aistudio ask`, respond to the prompt. In a script, it stops with exit code 3 unless you use `--yes`, which auto-approves everything. To use a coding agent, run `aistudio skills install`; the agent passes questions and approval requests to you but cannot sign in for you. Changes are only proposed if they are enabled for your organization.
Why can’t I run the CLI or get an answer, and what can I try?
If you see `aistudio: command not found`, add `~/.local/bin` to your `PATH` and open a new terminal. If the installer says the command was refused, reopen Install CLI and select Generate new command. For an expired session, run `aistudio login`; if the CLI cannot refresh a session, retry or allow the host named in the error through your VPN or proxy. If an answer never arrives, retry; if the issue persists, run `aistudio -v ask "…" 2> trace.txt` and send Support the trace and thread ID.
