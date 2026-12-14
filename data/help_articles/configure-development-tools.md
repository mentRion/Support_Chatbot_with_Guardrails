# Configure development tools

Jira can be connected to a range of development tools to help keep your space tracking in sync with your development work.

Connect to source code management tools, like **Bitbucket** or **GitHub**, where you can:

- configure work items to automatically transition when certain events occur in your repository, such as commits and branches created, pull requests merged and declined, and more
- create branches, pull requests, and commits directly from work items in Jira
- see every work item with its related commits, branches, builds, and pull requests in Jira
- see your deployments (if you have enabled Bitbucket Pipelines)

Connect to **Crucible** for code reviews, where you can:

- configure work items to automatically transition when a review changes status
- see every work item with its related reviews in Jira

Connect to **Bamboo**, and you can see every work item with its related builds and deployments in Jira.

## Connecting Jira to your development tools

Make sure that you have the right permissions. You need to be a Jira administrator to connect Jira to another app. You also need to be an administrator for your development tool.

Bitbucket isn’t available in the Atlassian Government environment.

Follow the instructions on [Integrating with development tools](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-development-tools/ "https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-development-tools/") *(Jira admin documentation)* to connect Jira to your development tools.

## Configuring Jira and your development tools

Some features will be automatically enabled when you connect Jira to your development tools. Others require some additional configuration. Each feature is listed below, including the configuration work required to set it up.

### Development panel on work items

The **Development panel** is shown on every work item, and helps you to evaluate the development status of a work item at a glance. If you need to investigate further, click any item to display more details, or drill down into the development tool.

You don't need to do any further configuration once you have connected Jira to your development tools. However, your team will need to know how to reference work items in their development work.

Learn more: [Referencing work items in your development work](https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/ "https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/")

We're gradually rolling out a [work item](https://support.atlassian.com/jira-work-management/docs/what-is-the-new-jira-issue-view/ "https://support.atlassian.com/jira-work-management/docs/what-is-the-new-jira-issue-view/"), which you may see on your boards and in your backlog. The work item detail view will look a little different and some procedures will change slightly. Take a look at [our info page](https://support.atlassian.com/jira-work-management/docs/what-is-the-new-jira-issue-view/ "https://support.atlassian.com/jira-work-management/docs/what-is-the-new-jira-issue-view/") to see what's changed and get the latest updates.

### View development information on the Jira board

Once you’ve connected your development tools and your team is using work item keys in branch names, commit messages, and pull requests, you’ll start seeing development information on your Jira board. Work item cards will display development icons to indicate when they have pull requests, branches, commits, or deployments associated with them, so you can see at a glance how work is progressing. You can hover over the icons to view the details of the development activity, and click through to go to your connected development tool.

Development icons will show on your Jira board as long as:

- At least one of the work items on your board has development data linked to it.
- Your board contains less than 100 work items.

### View development information on the Development page

Once you’ve connected your development tools to Jira and your team is using work item keys in branch names, commit messages, and pull requests, you’ll start seeing development information on the Development page.

Once set up, you’ll see:

- Key metrics like pull request cycle time and deployment frequency, showing your team’s delivery health.
- Related work like pull requests, vulnerabilities, and deployments from apps connected to Jira—so you can view details, see who’s working on what, and jump straight into code.
- Work suggestions with proactive, actionable recommendations to resolve blockers and boost your team’s progress.

[Read more information about Development in Jira](https://support.atlassian.com/jira-software-cloud/docs/work-with-development-in-jira-cloud/ "https://support.atlassian.com/jira-software-cloud/docs/work-with-development-in-jira-cloud/").

### View work item information in your developer tools

If you have connected Jira to one of the supported developer tools, like Bitbucket, GitHub, GitLab, Fisheye/Crucible, or any other source code tools available on the Marketplace, you will be able to view information about the work items in those tools. For example, in Bitbucket, you'll be able to see the work items that were referenced in a changeset; in Bamboo, you'll be able to see the work items linked to a plan's builds.

Here's an example of a work item key (MSP-15) in a commit message in Bitbucket:

When you click the work item key in Bitbucket, you'll see the work item view:

Learn more: [Bitbucket Cloud](https://support.atlassian.com/bitbucket-cloud/docs/connect-bitbucket-cloud-to-jira-software-cloud/ "https://support.atlassian.com/bitbucket-cloud/docs/connect-bitbucket-cloud-to-jira-software-cloud/"), [GitHub](https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/ "https://support.atlassian.com/jira-cloud-administration/docs/integrate-with-github/"), [Bamboo](https://confluence.atlassian.com/bamboo/integrating-bamboo-with-jira-applications-289276945.html "https://confluence.atlassian.com/bamboo/integrating-bamboo-with-jira-applications-289276945.html"), [Fisheye](https://confluence.atlassian.com/fisheye/jira-integration-in-fisheye-960155422.html "https://confluence.atlassian.com/fisheye/jira-integration-in-fisheye-960155422.html"),[Crucible](https://confluence.atlassian.com/crucible/jira-integration-in-crucible-298977521.html "https://confluence.atlassian.com/crucible/jira-integration-in-crucible-298977521.html")

### Create branches, commits and pull requests from a work item

If you’ve connected a source code management tool like Bitbucket or GitHub, you can create branches directly from work items in Jira via the **Create branch** link in the Development panel. The link will open your connected code tool and launch the process of creating a branch for you. If you have multiple tools connected, you can choose where you'd like to create the branch.

Once a branch is created and linked to a work item, you can also create commits and pull requests via the Development panel on a Jira work item.

### Workflow triggers

You can configure triggers in workflows that respond to events in your linked development tools. This helps your team keep their work item statuses in sync with their development work, rather than lagging behind. For example, when a developer creates a branch in Bitbucket to start work on a work item, they can reference the work item in the branch name, and the work item will automatically be transitioned from 'Open' to 'In progress'.

You'll need to add triggers to your workflow(s) after connecting Jira to your development tools. We recommend that you read our guide on configuring workflow triggers.

Learn more about [configuring workflow triggers](https://support.atlassian.com/jira-cloud-administration/docs/configure-workflow-triggers/ "https://support.atlassian.com/jira-cloud-administration/docs/configure-workflow-triggers/") (*Jira admin* documentation)

### Development information on the release page

If you’ve enabled the Releases feature in Jira and you’re using versions to organize your team’s work, you can use the release page to view the progress of a version and determine what is likely to ship, at a glance. You can see all of the work items in the version, broken down by status category, as well as potential problems that could affect the release of the version (e.g. work item that should be in the release but are part of unmerged pulled requests, work items that haven't had code reviews, or broken builds).

To view development information on the release page:

1. Log in to Jira and go to your space.
2. Select **Releases** in the space menu.
3. Select a version from the list.
4. Look for the **Development** column in the table of work items.

Once you have connected Jira to your development tools, you don't need to do any further configuration to see development information on the release page. However, your team will need to know how to reference work items in their development work.

Learn more: [Referencing work items in your development work](https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/ "https://support.atlassian.com/jira-software-cloud/docs/reference-issues-in-your-development-work/")

**Need help?** If you can't find the answer you need in our documentation, we have other resources available to help you. See [Getting help](https://support.atlassian.com/jira-software-cloud/docs/get-help-with-jira-software-cloud/ "https://support.atlassian.com/jira-software-cloud/docs/get-help-with-jira-software-cloud/").

Was this helpful?

Yes

No

It wasn't accurateIt wasn't clearIt wasn't relevant

Provide feedback about this article

## Still need help?

The Atlassian Community is here for you.

[Ask the Community](https://community.atlassian.com/forums/create-post-step-1?add-tags=jira-software,Cloud)

- [Use Jira Cloud with other apps](/jira-software-cloud/docs/use-jira-cloud-with-other-applications/)
- Configure development tools
- [Configure collaboration tools](/jira-software-cloud/docs/configure-collaboration-tools/)
- [Use Jira Cloud for Sheets](/jira-software-cloud/docs/use-jira-cloud-for-sheets/)
- [What is the space toolchain in Jira?](/jira-software-cloud/docs/what-is-the-connections-feature/)
- [Integrate Jira Cloud with Gmail](/jira-software-cloud/docs/integrate-jira-cloud-with-gmail/)

On this page[Connecting Jira to your development tools](/jira-software-cloud/docs/configure-development-tools/#Connecting-Jira-to-your-development-tools)[Configuring Jira and your development tools](/jira-software-cloud/docs/configure-development-tools/#Configuring-Jira-and-your-development-tools)[Development panel on work items](/jira-software-cloud/docs/configure-development-tools/#Development-panel-on-work-items)[View development information on the Jira board](/jira-software-cloud/docs/configure-development-tools/#View-development-information-on-the-Jira-board)[View development information on the Development page](/jira-software-cloud/docs/configure-development-tools/#View-development-information-on-the-Development-page)[View work item information in your developer tools](/jira-software-cloud/docs/configure-development-tools/#View-work-item-information-in-your-developer-tools)[Create branches, commits and pull requests from a work item](/jira-software-cloud/docs/configure-development-tools/#Create-branches--commits-and-pull-requests-from-a-work-item)[Workflow triggers](/jira-software-cloud/docs/configure-development-tools/#Workflow-triggers)[Development information on the release page](/jira-software-cloud/docs/configure-development-tools/#Development-information-on-the-release-page)

Community[Questions, discussions, and articles](https://community.atlassian.com/t5/jira-software/ct-p/jira-software)
