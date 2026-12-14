# How it works

You can easily import your public Zendesk help content into Intercom, which requires no code. This allows you to make Intercom your single source of truth for support articles and use them to power Intercom's AI features.

The Zendesk importer is built on a robust and resilient service pipeline that significantly reduces errors and improves the speed and reliability of your content integration.

Once your articles are in Intercom, you can:

- Use them to power Fin AI Agent and Copilot for accurate, automated answers.
- Make them accessible in the Inbox for teammates to share in conversations.
- Feature them in your Help Center for customers to self-serve.

**Tip**: The importer also extracts valuable source metadata from Zendesk, such as labels and categories, and applies them as tags to your articles in Intercom. This helps you organize content and apply rules for more effective AI resolution.

**Note:** This will attempt to migrate **all** of your published help articles from Zendesk. To add specific articles, we recommend copying and [adding them to the Knowledge Hub](https://www.intercom.com/help/en/articles/9357931-creating-and-managing-public-articles) in Intercom individually.

---

# Choosing how to connect your data

You have two options for how your Zendesk content is managed in Intercom.

### Import content

Choose this option if you want to make Intercom your new single source of truth. You'll first connect and sync your Zendesk content, then trigger the import separately from Knowledge > Sources to convert it into native Intercom articles.

- This performs a one-time migration of all your published Zendesk articles into Intercom.
- Once imported, the connection is severed. Changes made in Zendesk will *not* be reflected in Intercom. This conversion is irreversible.
- You can then edit and manage these articles directly within Intercom.

  To import, first connect and sync your Zendesk source using the steps below. Once the sync is complete, go to **Knowledge > Sources**, click **Manage** on your synced Zendesk source, select **Import content**, and then confirm the import.

**Note:** Import now happens in two separate steps. First, connect and sync your Zendesk content using the steps below. Once the sync is complete, go to **Knowledge > Sources**, click **Manage** on your synced Zendesk source, select **Import content**, and then confirm the import to convert it into native Intercom articles — this step is manual and won't run automatically once the sync finishes. Once you import, the sync is deleted, any Zendesk sync filtering is removed, and your content becomes regular editable articles in your workspace. Importing is irreversible.

### Sync content

[Choose this option to sync](https://www.intercom.com/help/en/articles/6717804-sync-public-articles-with-zendesk) a continuously updated, view-only version of your content. Zendesk remains your source of truth.

- This is ideal for powering Fin AI Agent with your existing knowledge base without migrating.
- The sync is reliable and transparent, ensuring Fin always has the latest content.
- You will continue to edit and manage your articles in Zendesk.

---

# Before you import

Before starting, we recommend enabling **Search engine indexing** in your Help Center settings to prevent any delays in your articles appearing in search results. You can do this by going to [Settings > Help Center](https://app.intercom.com/a/apps/_/settings) and clicking on "configure and style":

You will find the option to enable the index search under **General** > **Privacy**:

**Note:** Content is imported in whatever language was set in Zendesk. For English, only EN-US, EN-UK, and EN-CA are supported — there's no generic EN option. Imported articles also won't be placed in a collection automatically; you'll need to organize them manually after import.

---

# Connecting via API token

Use this method to import your Zendesk content using a secure API token.

## Step 1: Generate a Zendesk API token

First, generate an API token in your Zendesk Admin Center.

1. In Zendesk, go to the **Admin Center**.
2. Navigate to **Apps and integrations** > **APIs** > **Zendesk API**.
3. Click the **API token** tab and click **Add API token**.
4. Give the token a descriptive name (e.g., "Intercom Integration") and copy it. Copy it and save it somewhere safe. Zendesk won't show it again.

## Step 2: Connect Zendesk in Intercom

1. From your Intercom workspace, go to **[Knowledge](https://app.intercom.com/a/apps/_/knowledge-hub/overview)** [> **Sources**](https://app.intercom.com/a/apps/_/knowledge-hub/overview).
2. Under **Public articles**, find Zendesk and click **Sync or Import**.
3. Enter your connection details:

   - **Enter Subdomain:** Provide your Zendesk subdomain (e.g.,`mydomain.zendesk.com`).
   - **Choose Authentication:** Select **API Token** to connect.
   - Click **Connect**.

   - You can optionally toggle "Sync articles for signed-in users" to include content only visible to authenticated users.

     When the **Connect** process is done you can move on to the next step.
4. After Zendesk connects to Intercom, you can use the **Metadata** tab to pre-filter exactly which content from Zendesk should be brought into Intercom. Choose from core fields or custom tags to extend your filtering and targeting. Click **+ Add Filter** to narrow down content based on specific criteria like Categories, Labels, or Timestamps. If you skip this step, the importer will bring in all eligible content by default.
5. Use the **Target** tab to decide where your imported content is used in Intercom.

   - **Fin AI Agent:** Toggle this on to use Zendesk articles for automated customer answers.
   - **Copilot:** Enable this to provide suggested answers to your teammates.
   - **Help Center:** Toggle this on if you want to publish the Zendesk content directly into your Intercom Help Center.
   - **Audience Control:** Choose which specific audiences (e.g., "Enterprise plan" or "UK audience") can see this content.
6. Do a final check of your configuration before starting the import.

   - Enter a custom name for the import to identify it in your Knowledge list (e.g., "Zendesk - Public Support").
   - Check the summary to see exactly how many articles and fields are being imported based on your metadata filters.
   - Double-check that your **Available in** and **Audience** settings are correct.
7. Click **Sync and set live** to begin the transformation of your Zendesk content into Intercom articles.

---

# Connecting via OAuth

## Step 1: Authenticate Zendesk

To import your content, you first need to authenticate your Zendesk source:

1. Enter your Zendesk **subdomain** (e.g., `mydomain.zendesk.com`).
2. Select **OAuth** as your authentication method.
3. Click **Connect**.

Once the connection is established, you can optionally toggle **Sync articles for signed-in users** to include content only visible to authenticated customers. Click **Next** when the connection is successful.

Your subdomain is the part of your URL before `.zendesk.com`. For example, if your URL is `https://help.zendesk.com`, your subdomain is `help`.

## Step 2: Metadata

After Zendesk connects to Intercom, use the **Metadata** tab to pre-filter exactly which content should be brought into Intercom:

- Choose from core fields or custom tags to narrow your import.
- Click **+ Add Filter** to select content based on specific criteria like **Categories**, **Labels**, or **Timestamps**.

If you skip this step, the importer will bring in all eligible content by default.

## Step 3: Target

Use the **Target** tab to decide where your imported content is used in Intercom:

- **Fin AI Agent:** Toggle this on to use Zendesk articles for automated customer answers.
- **Copilot:** Enable this to provide suggested answers to your teammates.
- **Help Center:** Toggle this on to publish Zendesk content directly into your Intercom Help Center.
- **Audience Control:** Choose which specific audiences (e.g., "Enterprise plan") can see this content.

## Step 4: Review

Do a final check before you start the import:

1. Enter a custom name for the import to identify it in your **Knowledge** list (e.g., "Zendesk - Public Support").
2. Check the summary to see the number of articles and fields being imported.
3. Double-check that your **Available in** and **Audience** settings are correct.

Click **Sync and set live** to begin.

---

# Importing with the legacy importer

1. To start importing public articles, go to [Knowledge Hub > Sources](https://app.intercom.com/a/apps/_/knowledge-hub/overview).
2. Under **Public articles**, find Zendesk and click **Sync or Import**.
3. Now enter your Zendesk subdomain and choose the option to “Import content” then go ahead and click **Import.**

**Note:**

- The legacy importer will be deprecated after April 25th. After this date:

  - Manual and automatic syncs will stop.
  - You can still run a one-time import at any time, but syncing won't resume until you move to the new importer.
  - Once you're on the new importer (or after you edit a migrated source), you'll have access to the new filters and metadata features.
- To start an article import from Zendesk using the legacy importer, you must log in with Admin access to authenticate.
- You'll need to choose the target Help Center in Intercom if using [Multi Help Center](https://www.intercom.com/help/en/articles/8170953-create-and-manage-multiple-help-centers).
- If you import your Zendesk articles will be converted into native public articles you can manage in Intercom.
- To import multilingual articles from Zendesk, you will need to [add the additional languages in your Help Center settings](https://www.intercom.com/help/en/articles/3107388-support-multiple-languages-in-your-help-center), in order for the imported translations to be visible.
- Your Intercom Help Center custom domain must be configured before the import for the redirects to be generated using the custom domain.

Now, wait for the import to complete. During this time we’ll crawl your docs site, import **all of your published articles**, and place them in Help Center collections that match the structure of your existing knowledge base. This could take anywhere from a few minutes to an hour or more. We'll send you an email when it's done, so there's no need to wait around 😄

After the migration has completed, refresh the **Content** page in [Knowledge](https://app.intercom.com/a/apps/_/knowledge-hub/all-content) to see your imported articles in folders on the left sidebar.

Learn how to [manage public articles](https://www.intercom.com/help/en/articles/9357931-create-and-manage-public-articles#h_19ed7fc483) from Knowledge and enable them for Fin AI Agent and Copilot.

**Important:** If you haven't already, you’ll need to [turn your Help Center on](https://www.intercom.com/help/en/articles/1970126-set-up-your-help-center#h_f6d2986b64) or your articles won’t go live and can't be enabled for Fin or Copilot.

### After April 25th

Once the legacy importer is deprecated, here's what changes:

- Manual and automatic syncs will stop.
- You can still run a one-time import at any time, but syncing won't resume until you move to the new importer.
- Once you're on the new importer (or after you edit a migrated source), you'll have access to the new filters and metadata features.

---

# After the connection

We’ll begin crawling your Zendesk site, importing your published articles, and structuring them into collections that match your existing knowledge base. **Any labels or categories from Zendesk will be added as tags to the articles in Intercom**. Imported articles won't be placed in a collection automatically — use the imported tags to filter and organize your content.

This process can take anywhere from a few minutes to an hour. We'll send you an email once it's complete. You can check the status at any time in **Knowledge** > **Sources**.

After the import is complete, go to **Knowledge** > **All Content** to find your imported articles. They'll appear as individual articles — not inside a collection. Use the tags imported from Zendesk to filter and organize them.

---

# How Zendesk metadata is imported

To save you time, the importer automatically brings the structure of your Zendesk knowledge base into Intercom.

Zendesk metadata like labels, categories, and content tags are all imported and converted into tags on your Intercom articles.

This metadata is critical for making your content useful. With these tags automatically applied, you can:

- Filter your content in the **Knowledge** section to see articles by a certain category.
- Exclude irrelevant content from Fin AI Agent.
- Route answers to the right audience by creating specific Fin AI Agent audiences based on article tags.

For example, if you have content in Zendesk labeled "EMEA-only", that label will become a tag in Intercom. You can then create an audience for your European customers in Fin AI Agent and configure it to only use articles with the "EMEA-only" tag.

---

# Zendesk articles redirect

Article redirects are automatically generated during the import process — and with the new import pipeline, they're more reliable than ever. While Zendesk and Intercom article URLs are in different formats, redirects ensure that any existing links do not break after migration, preserving their SEO score.

The redirects are implemented in the form of permanent redirects ([HTTP 301 responses](https://developers.google.com/search/docs/crawling-indexing/301-redirects)).

## How redirect matching works

Redirects are matched on the stable numeric article ID embedded in the Zendesk URL — not the slug, which can change. This means all URL variants for the same article map to a single redirect record and the same Intercom article.

|  |  |
| --- | --- |
| **Visitor arrives at (original Zendesk URL)** | **Redirects to** |
| /hc/en-us/articles/12345678-how-to-reset-password | Intercom article |
| /hc/en-us/articles/12345678-reset-your-password | Same Intercom article |
| /hc/en-us/articles/12345678 | Same Intercom article |

**Note:** Redirects are created automatically during import and will never block the import if something goes wrong.

## Multilingual support

When importing collections and articles in multiple languages, each language variant will have its own redirect associated with the original Zendesk article URL.

## Reviewing existing redirects

After the import is complete, you can review the generated redirects through the **Domains** section in [Settings > Help Center > Configure and style](https://app.intercom.com/a/apps/_/settings/helpcenter/_/settings):

From here, scroll down to Domains and click "manage redirects":

The panel displays the original URL and the article/collection it redirects to.

**Important:**

- The redirects will only be displayed for the chosen custom domain. For instance, if you're importing articles from a Zendesk Help Center at `https://support.examply.com`, the redirects will appear in the domain section only if you have selected `support.examply.com` as your [custom domain](https://developers.intercom.com/docs/guides/help-center/custom-domains/) and you're using the HTTPS security protocol.
- If you aren't ready to switch over your CNAME to point at Intercom for your custom domain, you can still have the redirects created when importing from Zendesk by adding your custom domain in your Intercom Help Center, and selecting the option to use the HTTPS Security protocol.
- After the import you can [delete or edit the automatically created redirects, and manually create your own](https://www.intercom.com/help/en/articles/8491098-help-center-redirects-management-explained).
- With [Multi Help Center](https://www.intercom.com/help/en/articles/8170953-create-and-manage-multiple-help-centers), redirects are not connected to a specific Help Center. Instead, they are linked to a domain. This means that redirects will show up on any Help Center that is using the same domain as the one where the Zendesk articles were located.
- Redirects will be available for all articles that have been imported from Zendesk after September 22, 2022.

---

# Uncategorized content

If you have any uncategorized content on your site, Articles will automatically create a ‘General' collection for you. Collections help your users browse and easily find what they need, so consider [reorganizing these articles by topic](https://www.intercom.com/help/en/articles/56647-create-useful-collections-for-customers-to-explore) before you publish them.

---

# Content we don’t support yet

We’ll convert your content into formatting we support (e.g. copying images). However we don’t support the following formatting just yet:

- Video hosted on an unsupported provider (we only support [YouTube](https://www.youtube.com/), [Wistia](https://wistia.com/welcome), [Vimeo](https://vimeo.com/), [Loom](https://www.loom.com/), [Vidyard](https://www.vidyard.com/), [Streamio](https://www.streamio.com/streaming/), [JWPlayer,](https://jwplayer.com/) [Microsoft Stream](https://www.microsoft.com/en-gb/microsoft-365/microsoft-stream), [Brightcove](https://www.brightcove.com/en/), [Synthesia](https://www.synthesia.io/) and [Guidde](https://www.guidde.com/) so you’d need to upload the video to one of those sites and then embed it).

Importing from category/collection URL's also isn't supported. You'll need to import your knowledge base from the main URL.

---

# Articles with unsupported formatting

If there are any issues with importing your content, we'll add a **Review** label to the article so you can correct it before setting it live. Just open the article you need to review and read the recommendation that we’ve added. The recommendation acts as a placeholder so you’ll need to delete this and insert the content we recommend before you set the article live.

---

# FAQs

### What is my Zendesk subdomain?

This is the domain for your Zendesk account (not your Help Center URL). Your Zendesk subdomain is its unique identifier and there are a few ways to find it which you can [see here](https://support.zendesk.com/hc/en-us/articles/4409381383578-Where-can-I-find-my-Zendesk-subdomain-).

### My Help Center has articles in 2 languages but I’m only seeing one after the import?

Intercom will import all supported languages, but we will not enable that language for the Help Center. You will have to add the language in their [Help Center settings](https://app.intercom.com/a/apps/_/settings/helpcenter/_/settings), and after that the translation will be visible.

### I have an article localized in EN-US and EN-GB and it imported into two different articles?

Intercom only supports a short list of localized versions of languages: Portuguese / Brazilian Portuguese, German / German (Formal), Chinese Traditional / Simplified.

For English specifically, Intercom supports EN-US, EN-UK, and EN-CA — there's no generic EN option. In case of a locale clash, a separate article is created for each variant to avoid data loss.

### I have articles in Irish but they were not imported, what happened?

We only import articles in one of the [supported languages](https://www.intercom.com/help/en/articles/180-localize-intercom-to-work-with-multiple-languages) by the Intercom Messenger.

### The email says it imported “X” articles, but I only see “Y” in my Help Center?

The total listed in the email includes all the different languages that the article exists in. An article with translations in English, French and Portuguese will count as 3 articles in the email.

### What’s the difference between "Sync content" and "Import content" from Zendesk?

The main **difference between syncing content and importing content from Zendesk** is where you plan to edit your articles in the future.

- Choose to **sync content** if you want to keep Zendesk as your primary editor. This creates a view-only version of your articles in Intercom that stays up-to-date with your Zendesk knowledge base.
- Choose to **import content** if you want to migrate fully to Intercom. This creates an editable copy of your articles in Intercom, which becomes your new single source of truth.

### My articles still show the Zendesk icon even though they're editable in Intercom — should I reconnect as a sync to fix this?

No, you should not reconnect as a sync to fix a leftover Zendesk icon. If your articles are editable in Intercom, they were imported (not synced) and are already native Intercom articles — the Zendesk connection has been removed, and the icon is just a cosmetic leftover from the import. Reconnecting the source as a sync would turn these articles view-only again and block them from being indexed by search engines, since synced articles are excluded from indexing to avoid duplicate-content penalties with your Zendesk Help Center. If you want your native articles indexed by Google, leave the import in place — the icon has no effect on functionality or SEO.

**If I delete an article in Zendesk, will it also be removed from Interco**m?

Yes, **if you delete an article in Zendesk while you have an active sync set up, it will also be removed from Intercom.** This happens automatically during the next sync to ensure both knowledge bases remain consistent.

### Is it safe to use a Zendesk API key for authentication?

Yes, **it is safe to use a Zendesk API key for authentication.** This is a standard, secure method for connecting applications that grants Intercom specific permissions to access your articles without exposing your admin password or other sensitive account information.

---

💡**Tip**

**Need more help?** Get support from our [Community Forum](https://community.intercom.com/?utm_source=ii-help-center&utm_medium=internal)  
Find answers and get help from Intercom Support and Community Experts

---
