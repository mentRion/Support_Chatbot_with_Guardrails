# Revoking your credentials

In this article

# Revoking your credentials

If you believe your account credentials may be compromised, you can revoke all your authorizations to protect any enterprises you have access to. If you are a member of an enterprise with managed users, you can also choose to delete all your credentials.

Copy markdown

Copy markdownUse with any LLM[View as Markdown (opens in new tab)Open page in another tab](/api/article/body?pathname=/en/authentication/keeping-your-account-and-data-secure/revoking-your-credentials)[Ask Copilot (opens in new tab)Open directly in Copilot Chat](https://github.com/copilot?prompt=I%20need%20help%20with%20this%20GitHub%20Docs%20page%3A%20https%3A%2F%2Fdocs.github.com%2Fen%2Fauthentication%2Fkeeping-your-account-and-data-secure%2Frevoking-your-credentials.md)

## In this article

If you believe your account may be compromised, your hardware was lost or stolen, or you otherwise need to immediately revoke all access associated with your account, you can take action on all of your credentials at once to quickly reduce risk.

Depending on your account type, the following actions are available:

- **Revoke all SSO authorizations**: Remove your credentials' access to SSO-protected resources in an enterprise. This action removes SSO authorizations but does not delete the credentials themselves.
- **Delete all keys and tokens**: Permanently delete all your tokens and SSH keys. This option is available for members of an enterprise with managed users.

Warning

These actions are irreversible. Once you revoke authorizations or delete credentials, you cannot restore them. You will need to create new credentials and re-authorize them for any organizations or processes that require access.

These actions are recorded in the audit log for any enterprise you belong to, and you will receive an email notification confirming the action.

## [Understanding the impact](#understanding-the-impact)

Before taking action, consider the following:

- **Automations will break**: Any scripts, CI/CD pipelines, or automated processes that use your tokens will stop working.
- **Re-authorization required**: After revoking SSO authorizations, you will need to create new credentials and authorize them with each organization.
- **SSH access**: If you delete your SSH keys, you will need to generate new keys and add them to your account to continue using SSH.

## [Revoking all SSO authorizations](#revoking-all-sso-authorizations)

1. In the upper-right corner of any page on GitHub, click your profile picture, then click  **Settings**.
2. In the "Access" section of the sidebar, click **Credentials**.
3. Under "Danger zone", click **Revoke all**.
4. From the **Enterprise** dropdown, select the enterprise where you want to revoke your authorizations.
5. To confirm, type `USERNAME credentials` (replacing `USERNAME` with your username).
6. Click **Revoke authorizations**.

## [Deleting all keys and tokens](#deleting-all-keys-and-tokens)

You can bulk-delete your credentials if you are a member of an enterprise with managed users.

1. In the upper-right corner of any page on GitHub, click your profile picture, then click  **Settings**.
2. In the "Access" section of the sidebar, click **Credentials**.
3. Under "Danger zone", click **Delete all**.
4. To confirm, type `USERNAME credentials` (replacing `USERNAME` with your username).
5. Click **Delete keys and tokens**.

## [After revoking or deleting credentials](#after-revoking-or-deleting-credentials)

After taking action on your credentials:

1. **Create new credentials**: Generate new personal access tokens and SSH keys as needed. See [Managing your personal access tokens](/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens) and [Adding a new SSH key to your GitHub account](/en/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account).
2. **Re-authorize for SSO**: If your organizations require SSO, authorize your new credentials. See [Authorizing a personal access token for use with single sign-on](/en/authentication/authenticating-with-single-sign-on/authorizing-a-personal-access-token-for-use-with-single-sign-on) and [Authorizing an SSH key for use with single sign-on](/en/authentication/authenticating-with-single-sign-on/authorizing-an-ssh-key-for-use-with-single-sign-on).
3. **Update automations**: Update any scripts, CI/CD pipelines, or other automated processes with your new credentials.
4. **Review your security**: Consider enabling two-factor authentication and reviewing your authorized applications. See [Preventing unauthorized access](/en/authentication/keeping-your-account-and-data-secure/preventing-unauthorized-access).

## [Further reading](#further-reading)

- [Token expiration and revocation](/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation)
- [Reviewing your SSH keys](/en/authentication/keeping-your-account-and-data-secure/reviewing-your-ssh-keys)
- [Reviewing and revoking authorization of GitHub Apps](/en/apps/using-github-apps/reviewing-and-revoking-authorization-of-github-apps)
- [GitHub credential types reference](/en/organizations/managing-programmatic-access-to-your-organization/github-credential-types)
