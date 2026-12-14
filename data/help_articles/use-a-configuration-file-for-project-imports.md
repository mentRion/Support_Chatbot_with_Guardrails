# Use a configuration file for space imports

When importing multiple spaces using CSV files, a configuration file can help you save your preferences such as space settings, Jira fields, and user information. If any upcoming space imports have the same preferences, uploading a configuration file as part of the import can help you import spaces faster and consistently move the same fields and users across multiple spaces.

You can upload a configuration file along with your CSV file to bring in the following saved preferences from a previous import:

- Space details such as Jira space type, template type, and whether it’s team-managed or company-managed
- Specific CSV columns mapped to Jira fields present in the configuration file
- Specific user information present in the configuration file

This feature has been introduced in the [new Jira import experience](https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/"). The configuration file feature is also available in the [old import experience](https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/#Upload-your-file "https://support.atlassian.com/jira-cloud-administration/docs/import-data-from-a-csv-file/#Upload-your-file").

## Download a configuration file

To download a configuration file you must complete a space import.

1. You can download a configuration file at the end of a [CSV file import](https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/") in the **Review details** screen.
2. Select **Download a configuration file** and a JSON file with a .txt extension will be saved on your device.

This file will contain all the selections you made during the import and can be used to bring in the same preferences in your next import.

## Upload a configuration file

During a [CSV file import](https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/"), make sure to also upload a configuration file to bring in preferences from a previous import.

This feature is available in the [new import experience](https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/"). We recommend that you only upload the configuration file that you download from the new import experience in Jira to avoid errors.

To use a configuration file during an import:

1. From the navigation bar, select **Spaces**, then **Create** **space**, then **Import data**. Or, go to **Settings** (**⛭**), then **System**, then **External System Import**.
2. Select the app from which you’d like to import your data from. If you can’t find your app in the list, select **CSV** to use any CSV file to import your data.

   - If you select **Asana**, **ClickUp**, **monday**, or **Trello**, you can directly import data without a CSV file. Read about directly importing data from [Asana](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-asana-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-asana-into-jira/"), [ClickUp](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-clickup-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-clickup-into-jira/"), [monday](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-monday-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-monday-into-jira/"), or [Trello](https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-trello-into-jira/ "https://support.atlassian.com/jira-software-cloud/docs/import-data-directly-from-trello-into-jira/") into Jira.
   - In the **Upload a CSV file** screen, select **Upload a configuration file (optional)** and upload the configuration file you downloaded from a previous import.
3. Select **Next** and continue with the import.

The configuration file you upload will be prioritized over the CSV file in a space import. We recommend that you upload the right configuration file and not make any changes to the downloaded file.

The configuration file will pre-fill any data that is also available in the CSV file based on the preferences in your previous import. You will need to fill in any other remaining information that you’d like to import. The following information will be automatically pre-filled based on the information in your configuration file:

- In the **Set up a** **space** **in Jira** screen:

  - Jira space
  - Template
  - Space type
- In the **Map** **space** **fields** screen, the columns from the CSV file will be mapped to Jira fields based on your preferences in the configuration file.
- In the **Move users to Jira** screen, user information provided in the configuration file will be mapped to the users in the CSV file.

Work types and data regarding hierarchies are currently not saved in configuration files. Values need to be mapped to work types manually in the **Map values to work types** screen.

If there is information that is available in the configuration file but not available in the CSV file, you will be informed in the **Map** **space** **fields** and **Move users to Jira** screens. You can either move ahead without importing this information or go back to upload another configuration file and restart the import.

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
- Use a configuration file for space imports
- [Import data to Jira using a CSV file](/jira-software-cloud/docs/import-data-to-a-software-project-using-a-csv-file/)
- [Map CSV data to Jira fields](/jira-software-cloud/docs/mapping-csv-data-to-jira-fields/)
- [Map column data to work types](/jira-software-cloud/docs/map-column-data-to-issue-types/)
- Show more

On this page[Download a configuration file](/jira-software-cloud/docs/use-a-configuration-file-for-project-imports/#Download-a-configuration-file)[Upload a configuration file](/jira-software-cloud/docs/use-a-configuration-file-for-project-imports/#Upload-a-configuration-file)

Community[Questions, discussions, and articles](https://community.atlassian.com/t5/jira-software/ct-p/jira-software)
