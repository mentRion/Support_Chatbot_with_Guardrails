# Track AI credit usage and set limits – Figma Learn - Help Center

Who can use this feature

[Professional](https://www.figma.com/pricing/), [Organization](https://www.figma.com/pricing/), and [Enterprise](https://www.figma.com/pricing/) plans

[Admins and billing group admins](https://help.figma.com/hc/en-us/articles/4420557724439)

As an admin, you can track and manage how many paid AI credits each person can use. On the Enterprise plan, you can also set default user limits for your organization so you don’t need to configure each person separately.

**Note**: This article covers limits for individual people. See [Manage AI credits for billing groups](https://help.figma.com/hc/en-us/articles/39663732696087) to allocate your plan’s total paid credits across billing groups.

## Paid credit access options

You can manage a person’s paid credit access with these options:

- **Full access:** The person can use paid credits while credits are available to them.
- **Credit limit:** The person can use up to a set number of paid credits each month.
- **No access:** The person can use their included seat credits, but can’t use paid credits.
- **Organization default** or **billing group default** (Enterprise only): The person follows their billing group’s default, or the organization default if their group doesn’t have one

Paid credit limits apply to credits purchased through an AI credits subscription or pay-as-you-go billing. They don’t change the credits included with a person’s seat. Learn more about [how AI credits work](https://help.figma.com/hc/en-us/articles/33459875669015-How-Figma-AI-credits-work).

Paid credit access is managed by admins.

- On the Professional plan, admins can manage individual access.
- On the Organization plan, organization admins can manage individual access.
- On the Enterprise plan, organization admins can manage access for anyone on the plan, and billing group admins can manage access for people in their own groups.

### How individual limits work with other limits

A credit limit doesn’t reserve credits for that person. A person's credit limit, their [billing group limit](https://help.figma.com/hc/en-us/articles/39663732696087-Manage-AI-credits-for-billing-groups) (if applicable), and your plan's overall credits all apply independently. Whichever one runs out first blocks that person from using paid credits.

**Example**

Jesse has an individual credit limit of 300 credits a month, and he's in a billing group with a shared limit of 1,000 credits a month. If his billing group runs out of credits before he reaches his own 300 credit limit, he's blocked from further AI use—even though he hasn't hit his individual credit limit yet.

If his billing group still has plenty left but he reaches his 300 credit limit first, his own limit is what blocks him instead. He can request more credits from his admin, or wait until his monthly reset.

The same logic applies to your plan's overall credits: if the plan runs out, everyone is blocked, no matter what their individual or billing group limits allow.

## Set paid credit access for individual users

### Set access for one person

To manage paid AI credit access or limits for an individual:

1. Open the file browser and click  **Admin**.
2. Select the  **People** tab.
3. Select a user’s name to open their user management side panel.
4. In the **AI credits** section, click **Manage**.
5. In the modal, set their access. If you select **Custom credit limit**, use the slider to enter a monthly credit amount.
6. Click **Save**.

**Note**: You can also set access by clicking directly on a user’s access level from the **Paid AI credit access** column, or from the AI credits dashboard.

### Set access for multiple people at once

You can set AI credit access for users in bulk:

1. Open the file browser and click  **Admin**.
2. Select the  **People** tab.
3. Select multiple people using the checkboxes.
4. From the bulk actions menu, choose **Change paid AI credit access.**
5. In the modal, set their access. If you select **Custom credit limit**, use the slider to enter a monthly credit amount.
6. Click **Save**.

## Set default paid credit access for your organization (Enterprise only)

Admins can set a default credit limit for people across the plan. This gives current and new users a limit to follow without having to set a limit for each person separately.

If you’ve already set a custom limit for a user, they keep that limit until you [change their individual limit](#h_01ABCDEF0000000004) or [reset them to follow the default](#h_01ABCDEF0000000008). Changing the organization default won’t overwrite custom user limits.

To set a default limit for your organization:

1. Open  **Admin** from the file browser.
2. Select  **Settings**.
3. In the **Billing** section, select **Paid AI credit defaults**.
4. Choose **Full access (default)**, **Custom credit limit**, or **No access**. For a custom limit, set the monthly credit amount.
5. Review how many users will be updated and how many have custom settings that won’t change.
6. Click **Save**.

**Note**: Admins can also set up or update default credit limits by clicking the **Manage credit limits** button from the **AI credits** tab of the admin dashboard.

### Set default paid credit access for a billing group

You can also set a default for a specific billing group. A billing group default takes precedence over the organization default for people in that group. Custom user settings take precedence over both defaults.

Organization admins can manage default credit limits for any billing group. Billing group admins can manage defaults for their own groups, but can’t change the organization default.

**Organization admins**

1. Open **Admin** from the file browser.
2. Select **Settings**.
3. In the **Billing** section, select **Paid AI credit defaults**.
4. Under **Custom settings for billing groups**, select the group you want to manage.
5. Turn off **Use organization limit**.
6. Choose the group’s access option. For a custom limit, set the monthly credit amount.
7. Review the impact of your changes and click **Save**.

**Billing group admins**

1. Open **Admin** from the file browser.
2. Select your billing group in the sidebar.
3. Open the **AI credits** tab.
4. Click **Edit default limit**.
5. Turn off **Use organization limit**.
6. Choose the group’s access option. For a custom limit, set the monthly credit amount.
7. Review the impact of your changes.
8. Click **Save**.

### Reset people to the default

You can remove a person’s custom setting so they follow their billing group default, or the plan default if their group doesn’t have one. Future changes to that default will also apply to them.

1. Open  **Admin** from the file browser.
2. Select the  **People** tab.
3. Open the person’s paid credit access controls, or select multiple people and choose **Change paid AI credit access** from the bottom toolbar.
4. Select **Default access**.
5. Click **Save**.

If there’s no applicable default, resetting restores full paid credit access.

**Tip**

You can use the **Custom credit limits** [filter from the **People** page](https://help.figma.com/hc/en-us/articles/4420842863255-View-members-and-guests) to identify users with custom limits.

## Track usage in the admin dashboard

On paid plans, admins can track AI credit usage across their plan in the admin dashboard.

To view AI usage:

1. Open the [file browser](https://help.figma.com/hc/en-us/articles/14381406380183-Guide-to-the-file-browser) by logging in to your account at [figma.com](https://figma.com/). If you’re in a file, click the  Figma menu > **Back to files.**
2. Click  **Admin**.
3. In the **AI credits** section, click **View**.

**Note**: You can also access the AI credits dashboard from  **Admin** >  **Billing**.

You can use filters to narrow results by seat type or billing group. Hover over a user’s seat credit usage to see how many credits they’ve used.

What you see in the AI credits dashboard depends on whether your plan has purchased additional AI credits. Select a tab below to learn more about each view.

**No additional credits purchased**

Before you have purchased any additional paid credits, the AI credits dashboard shows:

- **People using AI credits**: The number of users who have consumed AI credits during the current usage period.
- **People at seat credit limit**: The number of users who have used all the credits included with their seat for the current period.
- **Days until credits reset**: How many days remain until credits reset, along with the upcoming reset date.

**Ongoing credit subscription purchased**

When you have an ongoing AI credit subscription, the AI credits dashboard shows:

- **Monthly paid credit usage:** How many paid AI credits have been used during the current usage period, and how many remain in the subscription credit pool.
- **People using AI credits:** The number of users who have consumed AI credits during the current usage period.
- **Days until credits reset:** How many days remain until credits reset, along with the upcoming reset date.

**Pay-as-you-go billing enabled**

When pay-as-you-go billing is enabled without purchasing the ongoing AI credits subscription, the dashboard shows:

- **Pay-as-you-go credit usage**: How many AI credits have been used beyond included seat credits during the current usage period.
- **People using AI credits**: The number of users who have consumed AI credits during the current usage period.
- **Days until credits reset**: How many days remain until seat credits reset, along with the upcoming reset date.

**Ongoing credit subscription purchased and pay-as-you-go billing enabled**

When the credits subscription and pay-as-you-go billing are both being used, the dashboard shows:

- **Credit usage**: How many AI credits have been used during the current usage period, including usage from subscription credits and pay-as-you-go usage.
- **People using AI credits**: The number of users who have consumed AI credits during the current usage period.
- **Days until credits reset**: How many days remain until credits reset, along with the upcoming reset date.

### View historic usage

**Note**: Only admins on the Organization and Enterprise plan can view historic AI credit usage.

Admins can view AI credit usage from previous usage periods to understand trends or plan for future usage.

By default, the AI credits dashboard shows data for the current usage period. To view past usage periods:

1. In the **AI credits** dashboard, click the date range selector in the top right.
2. Select a previous usage period.

Admins can download a CSV of AI usage data by clicking  **Get CSV** in the top right.

**Note**: The date range you select in the dashboard only affects what’s shown on screen. CSV exports always include all available usage data and aren’t limited by the selected date range.

Historic usage data includes:

- **People who used AI credits:** The number of users who consumed AI credits during the selected usage period.
- **People at seat credit limit**: The number of users who reached their seat’s AI credit limit for the selected period.
- **Last activity:** The most recent time each person used an AI feature during that period.

**Note**: Historic data is available back to November 2025 and reflects data available at the time. Reports from older date ranges may not include all AI activity.

### View individual user usage

To see AI credit usage for an individual user:

1. From the file browser, click the  **Admin** tab.
2. Select the  **People** tab.
3. Select a person.
4. View the **AI credit usage** section in the side panel.

Individual users can [view their own credit usage from the main menu of any file](https://help.figma.com/hc/en-us/articles/33459875669015).

### View usage data of AI features in beta

**Note**: Only admins on Organization and Enterprise plans can download usage data for AI features in beta.

It may be helpful to understand current usage trends ahead of beta features moving into general availability. Organization admins can download a CSV from their AI credits dashboard to view usage data, which provides AI beta credit usage by product: Figma **Design**, **FigJam**, **Slides**, and **Make**.

To view current usage data of AI features in beta:

1. In the **AI credits** dashboard, hover over **Credits used in beta not included**.
2. Select **Download CSV**.
3. When the export is ready, you’ll receive an email with the CSV file.

The CSV file shows one user per row per metering period and details include, but are not limited to:

- Beta credits used, total
- Beta credits used, by product
- Credit allowance
- Billing group, if any
- And more

Figma will include more AI beta features in beta usage calculations over time.

Credit usage calculations for beta features are estimates. Credit usage is subject to change over time as Figma optimizes performance and as features move from beta into general availability.

**Note**: Beta usage data includes all periods since data became available, which can vary by feature. For features that have since moved to general availability, data is only available through the date of that transition.

## Track usage with the AI Usage API

Using a plan access token with the Figma REST API, organizations on the Enterprise plan are able to get up to a year of AI usage data. The AI Usage API lets you fetch per-user, per-day AI credit usage for your organization's plan. Each row reports the seat-level and plan-level credits a user consumed on a given day, along with the container (workspace, team, and billing group) the usage was attributed to.

With the AI Usage API, you can:

- Track AI credit consumption across your organization over time.
- Attribute usage to individual users, workspaces, teams, and billing groups.
- Build internal reporting and chargeback workflows on top of AI credit usage.

For more details about the API and the supported endpoints, see the [Figma developer documentation](https://developers.figma.com/docs/rest-api/ai-usage/).

## What happens when someone reaches their limit

When someone reaches their limit, they see an "Out of AI credits" message on the AI surface they're using. If they’ve hit their individual user limit, but more plan or billing group credits are still available, they can click the **Request more** button to request more credits from their admin.

Admins will receive a notification of the request via email and in app, and can choose whether to increase the individual’s AI credit limit.

[Learn more about AI credit requests](https://help.figma.com/hc/en-us/articles/33459875669015-How-AI-credits-work#h_01KHS83VXRE7WFXHW3P6GEATFR).

## Related resources

- [How AI credits work](https://help.figma.com/hc/en-us/articles/33459875669015-How-AI-credits-work) — What AI credits are, how they're included with each seat, and what drives consumption up or down.
- [Purchase Figma AI credits](/hc/en-us/articles/35865276858647) — Purchasing additional paid credits at the plan level.
- [Manage AI credits for billing groups](https://help.figma.com/hc/en-us/articles/39663732696087-Manage-AI-credits-for-billing-groups) — Setting a shared credit limit for a whole billing group instead of one person.
