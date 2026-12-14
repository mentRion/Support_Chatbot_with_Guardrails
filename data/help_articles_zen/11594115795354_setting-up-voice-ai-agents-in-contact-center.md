---
article_id: "11594115795354"
title: "Setting up voice AI agents in Contact Center"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11594115795354-Setting-up-voice-AI-agents-in-Contact-Center"
updated_at: "2026-12-10T04:17:00Z"
---

# Setting up voice AI agents in Contact Center

## Introduction

Use a voice AI agent in Contact Center to answer calls and route customers to your support team when needed. Connect your Amazon Connect instance, add the AI agent module to your contact flow, then activate the AI agent on the phone numbers you want it to answer.
Summary: ◀ ▼
Connect Amazon Connect to a voice AI agent in Contact Center to answer calls, then add its module to an inbound contact flow and configure routing for completed calls, escalations, and errors. Map phone numbers to a brand and activate the agent so it can handle calls and transfer customers to your support team when needed.
Use a voice AI agent in Contact Center to answer calls and route customers to your support
      team when needed. Connect your Amazon Connect instance, add the AI agent module to your
      contact flow, then activate the AI agent on the phone numbers you want it to answer.
Before you add an AI agent to a contact flow, create a voice AI agent in the AI agents workspace without activating it and verify it works
      according to your requirements. For more information, see Creating an AI agent for voice and Testing a voice AI agent .
You must be a Zendesk admin to set up the connection. You also need access to Amazon Connect
      to update the contact flow.
This article contains the following topics:
Preparing for setup Connecting Amazon Connect to AI agents Adding the AI agent module to a contact flow Mapping phone numbers and activating the AI agent

## Preparing for setup

Before you begin, make sure:
Your Contact Center CloudFormation stack is version 20261201 or later
          and the updated stack is active. Check your stack version and, if needed, request and complete a stack upgrade . Your Contact Center OAuth client is set up and connected. If needed, create an OAuth client and wait for its status to change to Connected . The phone numbers you want to use are claimed in your Amazon Connect instance.

## Connecting Amazon Connect to AI agents

After your stack is ready, start setup in Contact Center. Zendesk prepares the resources
        that connect Amazon Connect to your AI agents, including a contact flow module.
To connect Amazon Connect to AI agents
In Contact Center , under General in the sidebar, click AI agents . If an OAuth warning appears, set up or authorize your OAuth client. For more
          information, see Setting up an OAuth client in Contact Center . Click Start setup . Wait for the External AI agent status to change to Active and the Amazon Connect instance linked message to appear. The Connection details section lists the contact flow module you’ll add to your flow.
If setup fails, click Retry . If it continues to fail, check that your stack meets
        the version requirement and is active.

## Adding the AI agent module to a contact flow

Add the module that Zendesk provisioned to the inbound contact flow. When the AI agent
        escalates a call, the call returns to the contact flow, where your routing configuration
        determines which queue receives it.
To add the AI agent module to a contact flow
In Amazon Connect , select Routing > Flows . Open the inbound contact flow for the phone numbers you plan to assign to your AI
            agent. Add an Invoke module block and select the AI agent module listed in Connection
          details in Contact center > General > AI agents. Connect the preceding block's output, or the flow's entry point, to the Invoke module block's input. After the Invoke module block, add a Check contact attributes block.
          Check the user-defined contact attribute voice_ai_action to decide
          what happens when the call returns to the flow. For escalate , route the call to a human agent. To transfer to a
              queue, use Set working queue before Transfer to queue . For completed calls that return to the flow, route the call to Disconnect /
                hang up . The example below checks for complete and disconnect . If no condition matches, route the call to a fallback destination. The example
              uses the working queue. Configure the module’s error path so callers can continue to an appropriate
          destination if the module fails. The example plays a message and transfers the call
          to the working queue. Publish the contact flow.
For escalate , route the call to a human agent. To transfer to a
              queue, use Set working queue before Transfer to queue . For completed calls that return to the flow, route the call to Disconnect /
                hang up . The example below checks for complete and disconnect . If no condition matches, route the call to a fallback destination. The example
              uses the working queue.
This contact flow excerpt assumes you set the working queue earlier in the flow. It
        initializes voice_ai_action to unreachable so the call
        takes the no-match path if the value stays the same. If you adapt the example, replace YOUR_FLOW_MODULE_ID with your module’s ID and use the action identifiers
        from your flow.
{ "Actions" : [
    { "Identifier" : "InitializeVoiceAIAction" , "Type" : "UpdateContactAttributes" , "Parameters" : { "Attributes" : { "voice_ai_action" : "unreachable" }, "TargetContact" : "Current" }, "Transitions" : { "NextAction" : "InvokeVoiceAIAgent" , "Errors" : [
          { "ErrorType" : "NoMatchingError" , "NextAction" : "PlayModuleError" }
        ]
      }
    },
    { "Identifier" : "InvokeVoiceAIAgent" , "Type" : "InvokeFlowModule" , "Parameters" : { "FlowModuleId" : "YOUR_FLOW_MODULE_ID:$LATEST" }, "Transitions" : { "NextAction" : "CheckVoiceAIAction" , "Errors" : [
          { "ErrorType" : "NoMatchingCondition" , "NextAction" : "CheckVoiceAIAction" },
          { "ErrorType" : "NoMatchingError" , "NextAction" : "PlayModuleError" }
        ]
      }
    },
    { "Identifier" : "CheckVoiceAIAction" , "Type" : "Compare" , "Parameters" : { "ComparisonValue" : "$.Attributes.voice_ai_action" }, "Transitions" : { "NextAction" : "TransferToWorkingQueue" , "Conditions" : [
          { "Condition" : { "Operator" : "Equals" , "Operands" : [ "escalate" ] }, "NextAction" : "PlayTransferMessage" },
          { "Condition" : { "Operator" : "Equals" , "Operands" : [ "complete" ] }, "NextAction" : "EndCall" },
          { "Condition" : { "Operator" : "Equals" , "Operands" : [ "disconnect" ] }, "NextAction" : "EndCall" }
        ], "Errors" : [
          { "ErrorType" : "NoMatchingCondition" , "NextAction" : "TransferToWorkingQueue" }
        ]
      }
    },
    { "Identifier" : "PlayTransferMessage" , "Type" : "MessageParticipant" , "Parameters" : { "SkipWhenDTMFBufferEnabled" : "false" , "Text" : "Transferring you to an agent now." }, "Transitions" : { "NextAction" : "TransferToWorkingQueue" , "Errors" : [
          { "ErrorType" : "NoMatchingError" , "NextAction" : "TransferToWorkingQueue" }
        ]
      }
    },
    { "Identifier" : "PlayModuleError" , "Type" : "MessageParticipant" , "Parameters" : { "SkipWhenDTMFBufferEnabled" : "false" , "Text" : "There was a problem with the AI agent. Please hold while we transfer you." }, "Transitions" : { "NextAction" : "TransferToWorkingQueue" , "Errors" : [
          { "ErrorType" : "NoMatchingError" , "NextAction" : "TransferToWorkingQueue" }
        ]
      }
    },
    { "Identifier" : "TransferToWorkingQueue" , "Type" : "TransferContactToQueue" , "Parameters" : {}, "Transitions" : { "NextAction" : "EndCall" , "Errors" : [
          { "ErrorType" : "QueueAtCapacity" , "NextAction" : "EndCall" },
          { "ErrorType" : "NoMatchingError" , "NextAction" : "EndCall" }
        ]
      }
    },
    { "Identifier" : "EndCall" , "Type" : "DisconnectParticipant" , "Parameters" : {}, "Transitions" : {}
    }
  ]
}
Make sure to associate each phone number with the published contact
          flow .

## Mapping phone numbers and activating the AI agent

Map the Amazon Connect phone numbers to a Zendesk brand so you can select the numbers when
        you activate the AI agent. The mapping also determines the brand on the tickets created
        for those calls.
To map phone numbers and activate the AI agent
Map the Amazon Connect phone numbers to a Zendesk brand . Activate the AI agent with the phone number, see Connecting an AI agent to channels to interact with
          customers .
Make sure agents who receive escalated calls have access to the relevant Zendesk brand so
        they can open the ticket. For more information, see Adding or removing a team member from brands .

## Article Q&A

Click to view
What do I need before I connect Amazon Connect to a voice AI agent?
You must be a Zendesk admin and have access to Amazon Connect. Your Contact Center CloudFormation stack must be active and version 20261201 or later, your OAuth client must be connected, and the phone numbers must be claimed in your Amazon Connect instance. Create and test the voice AI agent without activating it before adding it to a contact flow.
How do I connect Amazon Connect to AI agents in Contact Center?
In Contact Center, go to General > AI agents. If prompted, set up or authorize your OAuth client, then click Start setup. Wait until External AI agent is Active and the Amazon Connect instance linked message appears. The Connection details section shows the contact flow module. If setup fails, click Retry; if it still fails, verify that your stack is active and meets the version requirement.
How do I route calls after adding the AI agent module to my contact flow?
In Amazon Connect, open the relevant inbound contact flow, add an Invoke module block using the module listed in Contact Center's Connection details, and connect it to the flow. After it, add a Check contact attributes block to evaluate voice_ai_action: route escalate to a human agent, complete or disconnect to hang up, and unmatched values to a fallback destination. Configure an error path, publish the flow, and associate the phone numbers with it.
How do I activate a voice AI agent for specific phone numbers?
Map the Amazon Connect phone numbers to a Zendesk brand, then activate the AI agent with the numbers you want it to answer. The mapping determines the brand on tickets created for those calls. Make sure agents who receive escalated calls can access the relevant brand.
What should I do when the AI agent escalates a call?
Configure the contact flow to route the call to a human agent when voice_ai_action is escalate. To transfer it to a queue, use Set working queue before Transfer to queue. Also ensure agents receiving escalated calls have access to the relevant Zendesk brand so they can open the ticket.
