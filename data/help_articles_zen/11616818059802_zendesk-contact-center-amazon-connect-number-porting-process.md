---
article_id: "11616818059802"
title: "Zendesk Contact Center (Amazon Connect) Number Porting Process"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11616818059802-Zendesk-Contact-Center-Amazon-Connect-Number-Porting-Process"
updated_at: "2026-12-09T05:48:49Z"
---

# Zendesk Contact Center (Amazon Connect) Number Porting Process

## Introduction

If you have an existing phone number that you use for support calls, you can port this number for use in Zendesk Contact Center, which Amazon Connect powers.
The workflow includes the steps below.
Before you start
To start this process, provide some information about your current number and your provider. Before you initiate a port request with AWS Support, keep the following in mind:
You must have a valid, paid Zendesk Contact Center subscription. You can't port numbers while you're on a trial plan. There are no exceptions. Regional requirements vary by country. Porting requirements, timelines, and documentation differ significantly by region. Review the Region requirements for ordering and porting phone numbers in Amazon Connect to understand what's required for your specific country.
Porting timelines are longer than typical carrier changes: US and Canada numbers: 2-4 weeks after all documents are verified. International numbers: 2-6 months for the complete process.
US/Canada Toll-Free numbers have special rules: After it's scheduled, the port date cannot be changed or cancelled . Plan carefully before submitting toll-free port requests
During the process, consider call forwarding. To provide a smooth transition, you can forward calls from your current provider to a temporary number in Contact Center until the port completes.
After a porting date is set by AWS, changing it can be difficult. Don't initiate ports until you are ready.
Ask your current carrier NOT to disconnect the number until you confirm the port is complete.
Prepare for advance configuration. AWS will load your number into your Amazon Connect instance 3-4 days before the scheduled port date so you can configure contact flows.
What to expect after your request

## Portability verification (5 business days)

AWS Support takes up to 5 business days to check telephone number portability with carriers. AWS Support notifies you:
If the provided documentation is valid for the porting request If your numbers qualify for porting If additional documents are required

## Document validation

After you submit your LOA and supporting documents, AWS:
Confirm the information on your LOA matches your current carrier's records Contact you if information needs to be corrected Submit the port request to your losing carrier
Timeline: This validation process typically takes 5-15 business days depending on country, carrier, and local regulations.

## Mutually agreed date scheduling

After your losing carrier approves the port request, they propose a port date. This is called the "mutually agreed date and time."

## Pre-port configuration (3-4 days before)

About 3-4 days before the mutually agreed port date, AWS:
Load your phone number(s) into your Amazon Connect instance Notify you that numbers are ready for configuration
Action required: You must now:
Sign in to your Amazon Connect admin console Go to Channels > Phone numbers Validate your numbers are listed Configure contact flows for each number Test your configuration before the port date
This is a critical step. If you don't configure your numbers before the port completes, calls fail even though the port succeeded.

## Port completion day

On the scheduled port date and time:
AWS completes the port as scheduled AWS notifies you when the process is finished You must verify the port was successful by placing test calls to ensure contact flows initiate correctly, verifying inbound calls route as expected, and checking that all numbers are active

## Keep your support case open

Keep the AWS Support case open until you've confirmed the port is working successfully. If you have questions at any point, update your support case.
Understanding the Amazon Connect porting process
The Amazon Connect porting process involves several parties and has key differences from traditional carrier porting:

## Key terminology

Losing carrier: Your current phone carrier that currently owns your telephone number Winning carrier: The Amazon Connect service provider that will own the number after porting Letter of Authorization (LOA): A legal document authorizing your current carrier to release your number Customer Service Record (CSR): Your account information on file with your current carrier, which must match the LOA Mutually agreed date and time: The scheduled date and time when both carriers will complete the port

## The porting workflow

You (if you own the AWS account) or Zendesk (if the AWS account is bundled with your Zendesk account) submit a support case to AWS Support requesting to port numbers AWS verifies portability with carriers (typically 5 business days) AWS provides a country-specific LOA template for you to complete after portability is verified You or Zendesk submit the completed LOA and required documents through a secure S3 link that AWS provides in the submitted case thread AWS validates documents with your losing carrier Losing carrier proposes a port date (mutually agreed date) AWS loads numbers into your instance 3-4 days before the port date for configuration Port completes on the scheduled date and time You verify the numbers are working correctly
Information to submit when porting a number

## Step 1: Create an AWS Support case

To initiate a port request, you must open a support case with AWS. Do not initiate the port until you're ready for your go-live date.
Sign in to the AWS Support Console Click Create case Select Account and billing Select Connect (Number Management) Select Number Porting Non-North America (for international) or general Number Porting North America (for US and Canada) Select General question in severity, or select a higher severity if needed for urgent porting cases

## Step 2: Provide required information in your support case

Include the following information in your AWS Support case:

## Required for all porting requests

Phone numbers to port in E.164 format: +[country code][phone number including area code]. For example, +120####1234 for US numbers, or +4420####4567 for UK numbers.
Your Amazon Connect instance ARN where the numbers should be ported
Current carrier name for the number(s) being ported
Desired port date and time , including time zone. You can't submit porting requests for USA DID and toll-free numbers more than 30 days before the porting date. For other countries, open a porting request as far in advance of your pending go-live date as possible.
Contact flow name where numbers should be mapped after porting
Your most recent billing statement from your current carrier (dated within 3 months)
Business contact information : A central point of contact who can act on behalf of your organization

## Country-specific requirements

Different countries require different documentation . Common requirements include:
Company registration documents (must be recent, typically within 6 months) Proof of business address Copy of authorized representative's ID or passport Proof of identity Local regulatory documentation
Review the complete list in the AWS Region requirements documentation for your specific country.
If the numbers being ported are from a supplier that uses a single invoice for all registered numbers, make sure you can request the following from your service provider:
A formal attestation letter (on letterhead from your service provider, signed and dated) that includes:
Confirmation that your company is the authorized account holder for all phone numbers under your master contract with the service provider The specific list of phone numbers being ported Confirmation that these numbers were provisioned under a single consolidated contract (not separate per-country agreements) Reference to the original contract number and date
An itemized billing or service record from the service provider showing:
Your company name and registered address on the account The phone number ranges or blocks assigned to your account The date range these numbers were active on the account Any service charges or usage details associated with those specific numbers by country

## Step 3: Complete the Letter of Authorization (LOA)

AWS Support will provide you with a country-specific LOA template . This is a legal document that authorizes your current carrier to release your number.

## Important LOA guidelines

All mandatory fields must be completed . Blank fields cause rejection. Information must match your current carrier's Customer Service Record (CSR) exactly . Mismatched names, addresses, or account numbers are the main cause of rejection. Contact your current carrier to confirm what information they have on file. Include required signatures from authorized representatives For US Toll-Free numbers: Include the last 8 digits of your account number to expedite approval

## Common LOA rejection reasons

Information doesn't match carrier's CSR (Customer Service Record) Missing signatures or incomplete fields Incorrect account numbers or phone numbers Outdated business address information

## Step 4: Upload documents securely

AWS Support will provide you with a secure Amazon S3 upload link specifically generated for your account. Do not proceed until you receive this link.
Upload all required documents:
Completed and signed LOA Recent billing statement All country-specific regulatory documents
Porting a number out of Contact Center

## Timeline

Your gaining carrier submits the request to the Amazon Connect service provider Amazon Connect reviews and approves the request (if your account is in good standing) The gaining carrier schedules and completes the port
Zendesk Contact Center does not control the timeline . Your gaining carrier controls this. Approval: Amazon Connect approves legitimate port-out requests promptly Completion: The actual port date is determined by your gaining carrier

## Required information for your gaining carrier

When requesting a port-out, your new carrier will likely need:
Your current phone number(s) in E.164 format Your Amazon Connect account information A completed Letter of Authorization (LOA) from your gaining carrier Your most recent billing statement from AWS Any country-specific documentation

## Get help with port-outs

For assistance with porting numbers out of Zendesk Contact Center, contact Zendesk Customer Support .
