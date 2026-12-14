# Import data to Jira using a CSV file

With the new import experience, you can easily transfer information from other project management tools into Jira, saving time and effort. This page provides instructions on how to import data into a new Jira space using a CSV file. If you already have an existing Jira space, you can also import your data into it. [Read how to import work into an existing Jira space](https://support.atlassian.com/jira-software-cloud/docs/import-issues-into-an-existing-space-in-jira-using-csv/ "https://support.atlassian.com/jira-software-cloud/docs/import-issues-into-an-existing-space-in-jira-using-csv/")

This import experience is available for Jira and Jira Service Management. To import your data into Jira Product Discovery, use our [old import experience](https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/ "https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/").

## Import data into a new space in Jira

You need to be an organization, site, or Jira administrator to use the new import experience.

In addition to administrators, users with permission to create team-managed spaces can create and import data into team-managed business spaces but won’t be able to move users. Instead, user fields in the new space will be unassigned and user tags in comments will appear as plain text.

[Read about Jira’s global permissions](https://confluence.atlassian.com/adminjiracloud/managing-global-permissions-776636359.html "https://confluence.atlassian.com/adminjiracloud/managing-global-permissions-776636359.html")

To import data into a new space in Jira using a CSV file:

1. Next to **Spaces** in the sidebar, select **Create** **space** ().
2. Scroll to the bottom of the sidebar then select **Import data**.

   - You can also navigate to the page through your settings. Select **Settings** (⛭), then **System**, then **External System Import** on the sidebar.
3. Select the app from which you’d like to import your data from.

   - If you can’t find your app in the list, select **CSV** to use any CSV file to import your data.
   - If you select **Asana**, **ClickUp**, **monday**, or **Trello**, you can directly import data without a CSV file. Read about directly importing data from [Asana](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-asana-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-asana-into-jira/"), [ClickUp](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-clickup-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-clickup-into-jira/"), [monday](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-monday-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-monday-into-jira/"), or [Trello](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-trello-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-trello-into-jira/") into a software or business space.

### Upload your CSV file

Upload the CSV file to begin the import. Make sure to [prepare and structure your CSV file](https://support.atlassian.com/jira-software-cloud/docs/prepare-a-csv-file-for-import/ "https://support.atlassian.com/jira-software-cloud/docs/prepare-a-csv-file-for-import/") before uploading and select **Next**.

If you selected an app in the previous step, follow the directions provided to export a CSV file from the app.

You can also upload a configuration file under **Upload a configuration file** to bring in preferences from a previous import. [What is a configuration file?](https://support.atlassian.com/jira-software-cloud/docs/use-a-configuration-file-for-project-imports/ "https://support.atlassian.com/jira-software-cloud/docs/use-a-configuration-file-for-project-imports/")

### Set up a new space in Jira

Select a Jira space you’d like to create. You can choose a business, service, or software space. If you select a software space, you’ll also need to select a template. The available templates are kanban and scrum.

Select **Show more** to change your **Space** **type**, **Access**, and **Key**. The default Access is **Open**,andtheKeywill automatically be selected for you. You can modify the Space name and Key later in the Space [Settings](https://support.atlassian.com/jira-software-cloud/docs/edit-a-projects-details/ "https://support.atlassian.com/jira-software-cloud/docs/edit-a-projects-details/"). Once you’re done, select **Next**.

### Map space fields

After setting up the space, you will need to map the column data to fields in Jira. Select **Next** once you’re done. [More on how to map data](https://support.atlassian.com/jira-software-cloud/docs/mapping-csv-data-to-jira-fields/ "https://support.atlassian.com/jira-software-cloud/docs/mapping-csv-data-to-jira-fields/")

#### Custom fields

To create custom fields, select the dropdown next to a listed CSV column, select **Create a new custom field**, and select a custom field type. [More about custom fields](https://confluence.atlassian.com/adminjiraserver/adding-custom-fields-1047552713.html "https://confluence.atlassian.com/adminjiraserver/adding-custom-fields-1047552713.html")

#### Enable value mapping

If you’d like to further map column values to [work types](https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-types/ "https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-types/"), make sure to map a column from the CSV to the **work type** field. If you’d like to establish hierarchy levels, map columns to **work item ID** and **parent** fields in addition to the **work type** field. [Read about mapping values to work types](https://support.atlassian.com/jira-software-cloud/docs/map-column-data-to-issue-types/ "https://support.atlassian.com/jira-software-cloud/docs/map-column-data-to-issue-types/")

### Map values to work types

If you mapped **work item ID**, **parent**, and **work type** fields in the previous step, you’ll be able to map values from the selected column to work types in Jira in this step. If you didn’t map these fields, this step will be skipped and you’ll be directly led to the **Move users to Jira** screen.

In this step, you will need to map the data within the column mapped to **work type** field in the **Map** **space** **fields** screen to work types in Jira. Select **Next** once you’re done.

This step is available only for software and business space imports. This screen will be skipped by default during service space imports.

Depending on your Jira Cloud plan, you can also create custom work types by selecting “**Create a new work type**” in the dropdown menu. [Read about structuring hierarchy](https://support.atlassian.com/jira-software-cloud/docs/map-column-data-to-issue-types/ "https://support.atlassian.com/jira-software-cloud/docs/map-column-data-to-issue-types/")

If you skip this step or don’t map some values to work types, they will be mapped to Task by default.

### Move users to Jira

Move users into your new space by adding a valid email address for each user to import their information into Jira. You can also choose not to add users in this step. Select **Next** when you’re done.

App admins can only add existing users from the site. To add new users, contact an organization admin to invite them before proceeding with the import. Any information of new users added on this page by app admins will not be imported.

Make sure to add email addresses and select user roles in Jira Service Management spaces. Users with missing email addresses or user roles will not be imported.

#### Manual vs. auto-population of email addresses

If your CSV has email addresses in columns containing user information, they will be automatically populated. If you’re manually adding email addresses, make sure to provide the correct email information for each user to avoid data loss and to import the right users into your space.

#### User data when users are not imported

If you choose not to import users, user fields such as assignee and reporter will be unassigned, user @mentions in comments will be converted to plain text, and commenter names will be displayed as Anonymous.

### Review space details

In this step, review how your data will be imported into Jira. If you’d like to save a configuration file on your device to use for your next import, select **Download a configuration file**. Select **Import** when you’re ready to begin the import.

The importer will automatically begin moving the data in the background. The status of your import will be visible on the page. You will also receive an email once the import is complete.

Once the data is imported, the work items will appear in [board view](https://support.atlassian.com/jira-software-cloud/docs/what-is-a-jira-software-board/ "https://support.atlassian.com/jira-software-cloud/docs/what-is-a-jira-software-board/") in Jira and queues in Jira Service Management.

#### Importing attachments

If your CSV file contains attachment links, publicly available files will be imported into your new space. Otherwise, they will be imported as web links. Please refrain from adding any tokens in CSV.

#### Fixing import errors

When importing, the first 30 rows of your CSV file are checked based on how you map column headers to Jira fields. Errors in the first 30 rows will be displayed in the **Map** **space** **fields** step for you to resolve. Your import can fail if errors are present after 30 rows. If your import fails or is partially complete, you should be able to download an error log at the end of the import. [Use the troubleshooting guide](https://support.atlassian.com/jira-software-cloud/docs/fix-errors-in-a-project-import/ "https://support.atlassian.com/jira-software-cloud/docs/fix-errors-in-a-project-import/") to fix errors and try importing your space again.

Contact [support](https://support.atlassian.com/contact/#/?inquiry_category=technical_issues&is_cloud=true&product_key=jira-work-management&support_type=customer "https://support.atlassian.com/contact/#/?inquiry_category=technical_issues&is_cloud=true&product_key=jira-work-management&support_type=customer") if you’re facing any issues with your import.

Was this helpful?

Yes

No

It wasn't accurateIt wasn't clearIt wasn't relevant

Provide feedback about this article

## Still need help?

The Atlassian Community is here for you.

[Ask the Community](https://community.atlassian.com/forums/create-post-step-1?add-tags=jira-software,Cloud)

- [Import data into Jira](/jira-software-cloud/docs/import-data-into-jira/)
- [Prepare a CSV file for import](/jira-software-cloud/docs/prepare-a-csv-file-for-import/)
- [Use a configuration file for space imports](/jira-software-cloud/docs/use-a-configuration-file-for-project-imports/)
- Import data to Jira using a CSV file
- [Map CSV data to Jira fields](/jira-software-cloud/docs/mapping-csv-data-to-jira-fields/)
- [Map column data to work types](/jira-software-cloud/docs/map-column-data-to-issue-types/)
- Show more

On this page[Import data into a new space in Jira](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Import-data-into-a-new-space-in-Jira)[Upload your CSV file](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Upload-your-CSV-file)[Set up a new space in Jira](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Set-up-a-new-)[Map space fields](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Map-)[Map values to work types](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Map-values-to-work-types)[Move users to Jira](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Move-users-to-Jira)[Review space details](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/#Review-)

Community[Questions, discussions, and articles](https://community.atlassian.com/t5/jira-software/ct-p/jira-software)
