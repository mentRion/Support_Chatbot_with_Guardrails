---
article_id: "11537138527898"
title: "Configuring organization hierarchy"
category: "General"
url: "https://support.zendesk.com/hc/en-us/articles/11537138527898-Configuring-organization-hierarchy"
updated_at: "2026-12-10T19:02:21Z"
---

# Configuring organization hierarchy

## Introduction

Organization hierarchy lets you model how organizations relate to one another, from a parent organization to its child organizations and other descendants. This can help you manage access when end users need to work with tickets across related organizations, without adding each user to every organization individually.
Summary: ◀ ▼
Organization hierarchy lets you link organizations through parent-child relationships and give end users access to tickets in their organization and descendant organizations. Configure ticket visibility and comment permissions to match your needs. Access extends downward only, and hierarchy settings don’t grant agents cross-organization ticket access.
Organization hierarchy lets you model how organizations relate to one another, from a
            parent organization to its child organizations and other descendants. This can help you
            manage access when end users need to work with tickets across related organizations,
            without adding each user to every organization individually.
Ticket access within an organization's hierarchy applies to end users only. It doesn’t
            grant agents ticket access across the hierarchy.
Understanding organization hierarchy Considerations Enabling organization hierarchy on your account Setting an organization's parent Setting end-user access to tickets within the organization hierarchy

## Understanding organization hierarchy

An organization hierarchy connects related organizations in a parent-child structure.
                A parent organization sits above its children, and an organization can have multiple
                children. All organizations below a given organization—including children,
                grandchildren, and further levels—are its descendants. Organizations above it are
                its ancestors.
For example, an organization might have this hierarchy:
Worldwide Pet Supplies
├── Petipet Retail
│ └── Petipet Online
└── Worldwide Veterinary Products
Here, Worldwide Pet Supplies is the parent of Petipet Retail and Worldwide Veterinary
                Products. Petipet Online is a child of Petipet Retail and a descendant of Worldwide
                Pet Supplies.
An organization can have only one parent, and a hierarchy can include multiple
                levels. Zendesk prevents circular relationships, so you can’t make Worldwide Pet
                Supplies a child of Petipet Online.
Organization hierarchy extends organization-based ticket access to include an
                organization’s descendants, but the hierarchy relationship alone doesn’t grant
                access. The user must have the appropriate ticket-access level, and their existing
                role and permissions continue to apply. Access extends downward through the
                hierarchy—not upward to parent organizations or across to sibling organizations.
End users can access tickets from organizations they’re permitted to access. End
                users with access to descendant organizations will see those organizations in the
                help center on the 'Organizational requests' tab, as described in Tracking your organization's support
                    requests . They can choose an organization to view its tickets, subject to
                their ticket-access level. They won’t see a single combined list of all tickets
                across the hierarchy.
If you use a custom help center theme, update it to display descendant organizations
                so end users can view eligible tickets on the Organizational requests page. See Adding support for organization hierarchy in the help center templating cookbook.

## Considerations

Users can belong to multiple organizations. If you've enabled multiple organizations for
                        users , consider all of a user’s memberships when determining which
                    organization tickets they can access. Users on team plans can belong to only one
                    organization. Merging organizations clears child relationships. When you merge an
                    organization, its child organizations aren’t carried over to the merged
                    organization. Their parent relationships are cleared, so review the hierarchy
                    and reconnect those organizations if needed. Deleting an organization doesn’t delete its children. Its child
                    organizations are detached and become top-level organizations.

## Enabling organization hierarchy on your account

An admin must enable organization hierarchy in Admin Center before you can set up
                parent-child relationships and set end-user ticket access. This step makes hierarchy
                configuration available on your account only.
To enable organization hierarchy
In Admin Center , click People in the sidebar, then select Configuration > End users . Select Enabled next to Organization hierarchy . Click Save .

## Setting an organization's parent

After enabling organization hierarchy, an admin or agent in a custom role with permission to manage
                organizations can set a parent on an organization’s record. Each organization can
                have only one parent. Zendesk prevents circular relationships and enforces a maximum
                hierarchy depth of 10 layers.
You can change or remove an organization’s parent at any time. Changing the parent
                moves the organization and its descendants to the new place in the hierarchy.
                Removing the parent makes the organization top-level while keeping its descendants
                attached.
To set an organization's parent
In Support , click Organizations ( ) in the sidebar. Find the organization you want to set up and click its name to open a
                        detailed view of the organization. In the Parent Organization field in the left panel, select the
                        organization's parent organization.

## Setting end-user access to tickets within the organization hierarchy

Ticket access follows the selected access level and organization membership.
Select the ticket access level that fits your organization's needs:
Can view own tickets only : Users can view only tickets they
                    submitted. Can view all org tickets : Users can view tickets associated with their
                    organization. Can view tickets in this org and descendant orgs : Users can view tickets
                    associated with their organization and all organizations below it in the
                    hierarchy.
For example, select Can view tickets in this org and descendant orgs when
                users need to access tickets for the organization and its child organizations.
                Access extends downward through the hierarchy, not upward to parent organizations or
                across to sibling organizations.
To set end-user access to tickets within the hierarchy
In Support , click Organizations ( ) in the sidebar. Find the organization you want to set up and click its name to open a
                        detailed view of the organization. In the Users field in the left panel, select the ticket access for
                        users in this organization: Can view own tickets only , Can view
                            all org tickets , or Can view tickets in this org and descendant
                            orgs . The Can view tickets in this org and descendant orgs option is available only if this organization has at least one
                            descendant. For either shared-access option, select comment permissions for users in
                        this organization: …but not add comments or ...and add
                            comments .

## Article Q&A

Click to view
How do I enable organization hierarchy on my Zendesk account?
An admin can enable it in Admin Center by going to People > Configuration > End users, selecting Enabled next to Organization hierarchy, and clicking Save. This makes hierarchy configuration available for the account.
How do I set a parent organization, and what limits apply?
After hierarchy is enabled, an admin or an agent in a custom role with permission to manage organizations can open an organization in Support and select its parent in the Parent Organization field. Each organization can have only one parent, circular relationships are blocked, and the hierarchy can be up to 10 layers deep. Changing a parent moves the organization and its descendants; removing a parent makes the organization top-level while keeping its descendants attached.
How can I give end users access to tickets in descendant organizations?
Open the organization in Support and choose Can view tickets in this org and descendant orgs in the Users field. This option is available only when the organization has at least one descendant. For either shared-access option, you can also choose whether users can add comments. Users can access tickets only according to their selected access level, organization memberships, and existing permissions.
Does organization hierarchy let agents or end users see all related organizations' tickets in one list?
No. Hierarchy-based ticket access applies to end users, not agents, and access extends downward to descendants—not upward to parent or across to sibling organizations. End users can select eligible organizations on the Organizational requests tab, but they won’t see one combined list of tickets across the hierarchy. A custom help center theme must be updated to display descendant organizations.
What happens to child organizations when I merge or delete an organization?
When you merge an organization, its child organizations aren’t carried over; their parent relationships are cleared, so you may need to reconnect them. Deleting an organization detaches its children, which become top-level organizations.
