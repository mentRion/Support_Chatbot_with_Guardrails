# Security log events

In this article

# Security log events

Learn about security log events recorded for your personal account.

## In this article

Note

This article contains the events that may appear in your user account's security log. For the events that can appear in an organization's audit log, see [Audit log events for your organization](/en/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/audit-log-events-for-your-organization)."

## [About security log events](#about-security-log-events)

The name for each audit log entry is composed of a category of events, followed by an operation type. For example, the `repo.create` entry refers to the `create` operation on the `repo` category. The reference information in this article is grouped by categories.

## [Audit log events](#audit-log-events)

### [account](#account)

`account.plan_change`
:   The account's plan changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [How GitHub billing works](/billing/managing-the-plan-for-your-github-account/about-billing-for-plans)

### [actions\_cache](#actions_cache)

`actions_cache.delete`
:   A GitHub Actions cache was deleted using the REST API.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actions_cache_id`, `actions_cache_key`, `actions_cache_scope`, `actions_cache_version`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

### [artifact](#artifact)

`artifact.destroy`
:   A workflow run artifact was manually deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `workflow_run_id`

### [billing](#billing)

`billing.budget_create`
:   A billing budget was created for a business or organization. Includes details about the budget limit, alerting preferences, and recipients.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_enabled`, `alert_recipient_user_ids`, `budget_limit_type`, `created_at`, `customer_id`, `exclude_cost_center_usage`, `expires_at`, `oauth_application_id`, `operation_type`, `pricing_target_id`, `pricing_target_type`, `status`, `target_amount`, `target_id`, `target_type`, `user_programmatic_access_name`

`billing.budget_delete`
:   A billing budget was deleted for a business or organization. Includes details about the removed budget and any alerting settings.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_enabled`, `budget_limit_type`, `created_at`, `customer_id`, `exclude_cost_center_usage`, `expires_at`, `oauth_application_id`, `operation_type`, `pricing_target_id`, `pricing_target_type`, `status`, `target_amount`, `target_type`, `user_programmatic_access_name`, `uuid`

`billing.budget_update`
:   A billing budget was updated for a business or organization. Includes details about the updated limit and alerting settings.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_enabled`, `budget_limit_type`, `created_at`, `customer_id`, `exclude_cost_center_usage`, `expires_at`, `oauth_application_id`, `old_alert_enabled`, `old_budget_limit_type`, `old_expires_at`, `old_pricing_target_id`, `old_pricing_target_type`, `old_target_amount`, `old_target_id`, `old_target_type`, `operation_type`, `pricing_target_id`, `pricing_target_type`, `status`, `target_amount`, `target_id`, `target_type`, `user_programmatic_access_name`

`billing.change_billing_type`
:   The way the account pays for GitHub was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Managing your payment and billing information](/billing/managing-your-github-billing-settings/adding-or-editing-a-payment-method)

`billing.change_email`
:   The billing email address changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `email`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing your payment and billing information](/billing/managing-your-github-billing-settings/setting-your-billing-email)

`billing.overage_policy_updated`
:   The premium request paid usage policy for your GitHub account was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Optimizing your budget configuration](/copilot/how-tos/manage-and-track-spending/manage-request-allowances#setting-a-policy-for-paid-usage)

### [billing\_customer](#billing_customer)

`billing_customer.azure_subscription_linked`
:   Azure subscription has been linked on this account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`billing_customer.azure_subscription_unlinked`
:   Azure subscription has been unlinked on this account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

### [business](#business)

`business.add_admin`
:   An enterprise owner was added to an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Inviting people to manage your enterprise](/admin/user-management/managing-users-in-your-enterprise/inviting-people-to-manage-your-enterprise)

`business.add_billing_manager`
:   A billing manager was added to an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

`business.add_member`
:   A member was added to an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `operation_type`

`business.add_support_entitlee`
:   A support entitlement was added to a member of an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `operation_type`

Reference
:   [Managing support entitlements for your enterprise](/admin/user-management/managing-users-in-your-enterprise/managing-support-entitlements-for-your-enterprise)

`business.remove_admin`
:   An enterprise owner was removed from an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Inviting people to manage your enterprise](/admin/user-management/managing-users-in-your-enterprise/inviting-people-to-manage-your-enterprise)

`business.remove_billing_manager`
:   A billing manager was removed from an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

`business.remove_member`
:   A member was removed from an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`business.remove_support_entitlee`
:   A support entitlement was removed from a member of an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Managing support entitlements for your enterprise](/admin/user-management/managing-users-in-your-enterprise/managing-support-entitlements-for-your-enterprise)

`business.security_center_export_code_scanning_metrics`
:   A CSV export was requested on the "CodeQL pull request alerts" page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `end_date`, `filename`, `operation_type`, `query`, `requested_at`, `start_date`

`business.security_center_export_coverage`
:   A CSV export was requested on the "Coverage" page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `filename`, `operation_type`, `query`, `requested_at`

`business.security_center_export_overview_dashboard`
:   A CSV export was requested on the "Overview Dashboard" page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `end_date`, `filename`, `operation_type`, `query`, `requested_at`, `start_date`

`business.security_center_export_risk`
:   A CSV export was requested on the "Risk" page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `filename`, `operation_type`, `query`, `requested_at`

`business.set_actions_cache_retention_policy`
:   The cache retention policy for GitHub Actions was set for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise)

`business.set_actions_cache_storage_policy`
:   The cache storage policy for GitHub Actions was set for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise)

`business.set_actions_fork_pr_approvals_policy`
:   The policy for requiring approvals for workflows from public forks was changed for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `policy`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise#enforcing-a-policy-for-fork-pull-requests-in-your-enterprise)

`business.set_actions_private_fork_pr_approvals_policy`
:   The policy for requiring approval for fork pull request workflows from collaborators without write access to private repos was changed for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `policy`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise#enforcing-a-policy-for-fork-pull-requests-in-private-repositories)

`business.set_actions_retention_limit`
:   The retention period for GitHub Actions artifacts and logs was changed for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `limit`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise#enforcing-a-policy-for-artifact-and-log-retention-in-your-enterprise)

`business.set_default_workflow_permissions`
:   The default permissions granted to the GITHUB\_TOKEN when running workflows were changed for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `default_workflow_permissions_value`, `name`, `oauth_application_id`, `operation_type`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise#enforcing-a-policy-for-workflow-permissions-in-your-enterprise)

`business.set_fork_pr_workflows_policy`
:   The policy for fork pull request workflows was changed for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `policy`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise#enforcing-a-policy-for-fork-pull-requests-in-your-enterprise)

`business.set_workflow_permission_can_approve_pr`
:   The policy for allowing GitHub Actions to create and approve pull requests was changed for an enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `workflow_permission_can_approve_pr_value`

Reference
:   [Enforcing policies for GitHub Actions in your enterprise](/admin/policies/enforcing-policies-for-your-enterprise/enforcing-policies-for-github-actions-in-your-enterprise#preventing-github-actions-from-creating-or-approving-pull-requests)

### [checks](#checks)

`checks.auto_trigger_disabled`
:   Automatic creation of check suites was disabled on a repository in the organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `visibility`

Reference
:   [REST API endpoints for checks](/rest/checks#update-repository-preferences-for-check-suites)

`checks.auto_trigger_enabled`
:   Automatic creation of check suites was enabled on a repository in the organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `visibility`

Reference
:   [REST API endpoints for checks](/rest/checks#update-repository-preferences-for-check-suites)

`checks.delete_logs`
:   Logs in a check suite were deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

### [codespaces](#codespaces)

`codespaces.allow_permissions`
:   A codespace using custom permissions from its devcontainer.json file was launched.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `origin_repository`

`codespaces.connect`
:   Credentials for a codespace were refreshed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `devcontainer_path`, `machine_type`, `name`, `oauth_application_id`, `operation_type`, `owner`, `public_repo`, `pull_request_id`, `user_programmatic_access_name`

`codespaces.create`
:   A codespace was created

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `devcontainer_path`, `machine_type`, `name`, `oauth_application_id`, `operation_type`, `owner`, `public_repo`, `pull_request_id`, `user_programmatic_access_name`

Reference
:   [Creating a codespace for a repository](/codespaces/developing-in-codespaces/creating-a-codespace-for-a-repository)

`codespaces.destroy`
:   A user deleted a codespace.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `owner`, `public_repo`, `pull_request_id`, `user_programmatic_access_name`

Reference
:   [Deleting a codespace](/codespaces/developing-in-codespaces/deleting-a-codespace)

`codespaces.export_environment`
:   A codespace was exported to a branch on GitHub.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `public_repo`, `user_programmatic_access_name`

`codespaces.restore`
:   A codespace was restored.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `owner`, `public_repo`

`codespaces.start_environment`
:   A codespace was started.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `devcontainer_path`, `machine_type`, `name`, `oauth_application_id`, `operation_type`, `owner`, `public_repo`, `pull_request_id`, `user_programmatic_access_name`

`codespaces.suspend_environment`
:   A codespace was stopped.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `devcontainer_path`, `machine_type`, `name`, `oauth_application_id`, `operation_type`, `owner`, `public_repo`, `pull_request_id`, `user_programmatic_access_name`

`codespaces.trusted_repositories_access_update`
:   A personal account's access and security setting for Codespaces were updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Managing access to other repositories within your codespace](/codespaces/managing-codespaces-for-your-organization/managing-repository-access-for-your-organizations-codespaces)

### [copilot](#copilot)

`copilot.cfb_seat_added`
:   A Copilot Business or Copilot Enterprise seat was added for a user and they have received access to GitHub Copilot. This can occur as the result of directly assigning a seat for a user, assigning a seat for a team, or setting the organization to allow access for all members.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `user_programmatic_access_name`

`copilot.cfb_seat_assignment_created`
:   A Copilot Business or Copilot Enterprise seat assignment was newly created for a user or a team, and seats are being created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `user_programmatic_access_name`

Reference
:   [About GitHub Copilot](/copilot/overview-of-github-copilot/about-github-copilot-for-business)

`copilot.cfb_seat_assignment_refreshed`
:   A seat assignment that was previously pending cancellation was re-assigned and the user will retain access to Copilot.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `user_programmatic_access_name`

`copilot.cfb_seat_assignment_reused`
:   A Copilot Business or Copilot Enterprise seat assignment was re-created for a user who already had a seat with no pending cancellation date, and the user will retain access to Copilot.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `owner`, `owner_type`, `user_programmatic_access_name`

`copilot.cfb_seat_assignment_unassigned`
:   A user or team's Copilot Business or Copilot Enterprise seat assignment was unassigned, and the user(s) will lose access to Copilot at the end of the current billing cycle.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `user_programmatic_access_name`

`copilot.cfb_seat_cancelled`
:   A user's Copilot Business or Copilot Enterprise seat was canceled, and the user no longer has access to Copilot.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `seat_assignment`

`copilot.cfb_seat_cancelled_by_staff`
:   A user's Copilot Business or Copilot Enterprise seat was canceled manually by GitHub staff, and the user no longer has access to Copilot.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `owner`, `owner_type`, `seat_assignment`

`copilot.code_review_organization_settings_updated`
:   Copilot code review settings were updated for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`copilot.code_review_repository_settings_updated`
:   Copilot code review settings were updated for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `old_settings`, `operation_type`, `public_repo`

`copilot.swe_agent_firewall_allowlist_updated`
:   Firewall allowlist for Copilot coding agent was updated for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`copilot.swe_agent_repo_disabled`
:   Specific repositories were disabled from using Copilot coding agent.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `public_repo`, `user_programmatic_access_name`

`copilot.swe_agent_repo_enabled`
:   Specific repositories were enabled to use Copilot coding agent.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `owner`, `owner_type`, `public_repo`, `user_programmatic_access_name`

`copilot.swe_agent_repo_enablement_updated`
:   Copilot coding agent access was updated for the organization's or user's repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `new_access`, `oauth_application_id`, `old_access`, `operation_type`, `owner`, `owner_type`, `user_programmatic_access_name`

### [dependabot\_alerts](#dependabot_alerts)

`dependabot_alerts.disable`
:   Dependabot alerts were disabled for all existing repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization#enabling-or-disabling-a-feature-for-all-existing-repositories)

`dependabot_alerts.enable`
:   Dependabot alerts were enabled for all existing repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization#enabling-or-disabling-a-feature-for-all-existing-repositories)

### [dependabot\_alerts\_new\_repos](#dependabot_alerts_new_repos)

`dependabot_alerts_new_repos.disable`
:   Dependabot alerts were disabled for all new repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization#enabling-or-disabling-a-feature-automatically-when-new-repositories-are-added)

`dependabot_alerts_new_repos.enable`
:   Dependabot alerts were enabled for all new repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization#enabling-or-disabling-a-feature-automatically-when-new-repositories-are-added)

### [dependabot\_closure\_request](#dependabot_closure_request)

`dependabot_closure_request.approve`
:   Dismissal of Dependabot alerts was approved.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_number`, `created_at`, `number`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Dependabot alerts](/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)

`dependabot_closure_request.cancel`
:   Dismissal request for Dependabot alerts was canceled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_number`, `created_at`, `number`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Dependabot alerts](/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)

`dependabot_closure_request.create`
:   Dismissal of Dependabot alerts was requested.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_number`, `created_at`, `number`, `oauth_application_id`, `operation_type`, `public_repo`

Reference
:   [Dependabot alerts](/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)

`dependabot_closure_request.deny`
:   Dismissal of Dependabot alerts was denied.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `alert_number`, `created_at`, `number`, `oauth_application_id`, `operation_type`, `public_repo`

Reference
:   [Dependabot alerts](/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)

### [dependabot\_repository\_access](#dependabot_repository_access)

`dependabot_repository_access.repositories_updated`
:   The repositories that Dependabot can access were updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

### [dependabot\_security\_updates](#dependabot_security_updates)

`dependabot_security_updates.disable`
:   Dependabot security updates were disabled for all existing repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization)

`dependabot_security_updates.enable`
:   Dependabot security updates were enabled for all existing repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

### [dependabot\_security\_updates\_new\_repos](#dependabot_security_updates_new_repos)

`dependabot_security_updates_new_repos.disable`
:   Dependabot security updates were disabled for all new repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization)

`dependabot_security_updates_new_repos.enable`
:   Dependabot security updates were enabled for all new repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

### [dependency\_graph](#dependency_graph)

`dependency_graph.disable`
:   The dependency graph was disabled for all existing repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization)

`dependency_graph.enable`
:   The dependency graph was enabled for all existing repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

### [dependency\_graph\_new\_repos](#dependency_graph_new_repos)

`dependency_graph_new_repos.disable`
:   The dependency graph was disabled for all new repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing security and analysis settings for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/managing-security-and-analysis-settings-for-your-organization)

`dependency_graph_new_repos.enable`
:   The dependency graph was enabled for all new repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

### [environment](#environment)

`environment.add_protection_rule`
:   A GitHub Actions deployment protection rule was created via the API.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#deployment-protection-rules)

`environment.create_actions_secret`
:   A secret was created for a GitHub Actions environment.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#environment-secrets)

`environment.create_actions_variable`
:   A variable was created for a GitHub Actions environment.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Store information in variables](/actions/learn-github-actions/variables#creating-configuration-variables-for-an-environment)

`environment.delete`
:   An environment was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#deleting-an-environment)

`environment.remove_actions_secret`
:   A secret was deleted for a GitHub Actions environment.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#environment-secrets)

`environment.remove_actions_variable`
:   A variable was deleted for a GitHub Actions environment.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Store information in variables](/actions/learn-github-actions/variables#creating-configuration-variables-for-an-environment)

`environment.remove_protection_rule`
:   A GitHub Actions deployment protection rule was deleted via the API.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#deployment-protection-rules)

`environment.update_actions_secret`
:   A secret was updated for a GitHub Actions environment.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#environment-secrets)

`environment.update_actions_variable`
:   A variable was updated for a GitHub Actions environment.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `environment_name`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Store information in variables](/actions/learn-github-actions/variables#creating-configuration-variables-for-an-environment)

`environment.update_protection_rule`
:   A GitHub Actions deployment protection rule was updated via the API.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `approvers`, `approvers_was`, `can_admins_bypass`, `environment_id`, `environment_name`, `new_value`, `old_value`, `prevent_self_review`

Reference
:   [Managing environments for deployment](/actions/deployment/targeting-different-environments/using-environments-for-deployment#deployment-protection-rules)

### [gist](#gist)

`gist.create`
:   A gist was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `gist`, `gist_id`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`, `visibility`

`gist.destroy`
:   A gist was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `gist`, `gist_id`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`, `visibility`

`gist.visibility_change`
:   The visibility of a gist was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `gist`, `gist_id`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`, `visibility`

### [git\_signing\_ssh\_public\_key](#git_signing_ssh_public_key)

`git_signing_ssh_public_key.create`
:   An SSH key was added to a user account as a Git commit signing key.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `title`, `user_programmatic_access_name`

Reference
:   [Telling Git about your signing key](/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key)

`git_signing_ssh_public_key.delete`
:   An SSH key was removed from a user account as a Git commit signing key.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `explanation`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `title`, `user_programmatic_access_name`

Reference
:   [Telling Git about your signing key](/authentication/managing-commit-signature-verification/telling-git-about-your-signing-key)

### [hook](#hook)

`hook.active_changed`
:   A hook's active status was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `active_was`, `actor_is_agent`, `actor_is_bot`, `created_at`, `events`, `hook_id`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `sponsors_listing_id`, `user_programmatic_access_name`

`hook.config_changed`
:   A hook's configuration was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_agent`, `actor_is_bot`, `created_at`, `events`, `hook_id`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `sponsors_listing_id`, `user_programmatic_access_name`

`hook.create`
:   A new hook was added.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_agent`, `actor_is_bot`, `created_at`, `events`, `hook_id`, `integration`, `name`, `oauth_application`, `oauth_application_id`, `operation_type`, `public_repo`, `sponsors_listing_id`, `user_programmatic_access_name`

Reference
:   [About webhooks](/get-started/exploring-integrations/about-webhooks)

`hook.destroy`
:   A hook was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_agent`, `actor_is_bot`, `created_at`, `events`, `hook_id`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `sponsors_listing_id`, `user_programmatic_access_name`

`hook.events_changed`
:   A hook's configured events were changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_agent`, `actor_is_bot`, `created_at`, `events`, `events_were`, `hook_id`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

### [integration](#integration)

`integration.create`
:   A GitHub App was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`

`integration.destroy`
:   A GitHub App was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`

`integration.manager_added`
:   A member of an enterprise or organization was added as a GitHub App manager.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `manager`, `name`, `operation_type`

Reference
:   [Adding and removing GitHub App managers in your organization](/organizations/managing-programmatic-access-to-your-organization/adding-and-removing-github-app-managers-in-your-organization#giving-someone-the-ability-to-manage-all-github-apps-owned-by-the-organization)

`integration.manager_removed`
:   A member of an enterprise or organization was removed from being a GitHub App manager.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `manager`, `name`, `operation_type`

Reference
:   [Adding and removing GitHub App managers in your organization](/organizations/managing-programmatic-access-to-your-organization/adding-and-removing-github-app-managers-in-your-organization#removing-a-github-app-managers-permissions-for-the-entire-organization)

`integration.remove_client_secret`
:   A client secret for a GitHub App was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`

`integration.revoke_all_tokens`
:   All user tokens for a GitHub App were requested to be revoked.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`

`integration.revoke_tokens`
:   Token(s) for a GitHub App were revoked.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`

`integration.suspend`
:   A GitHub App was suspended.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Suspending a GitHub App installation](/apps/maintaining-github-apps/suspending-a-github-app-installation)

`integration.transfer`
:   Ownership of a GitHub App was transferred to another user or organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`, `requester`, `requester_id`, `transfer_from`, `transfer_from_id`, `transfer_from_type`, `transfer_to`, `transfer_to_id`, `transfer_to_type`

Reference
:   [Transferring ownership of a GitHub App](/apps/maintaining-github-apps/transferring-ownership-of-a-github-app)

`integration.unsuspend`
:   A GitHub App was unsuspended.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`

Reference
:   [Suspending a GitHub App installation](/apps/maintaining-github-apps/suspending-a-github-app-installation)

`integration.update`
:   A GitHub App was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`

### [integration\_installation](#integration_installation)

`integration_installation.create`
:   A GitHub App was installed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`, `repository_selection`, `topic`, `trigger_id`, `user_programmatic_access_name`

Reference
:   [Authorizing GitHub Apps](/apps/using-github-apps/authorizing-github-apps)

`integration_installation.destroy`
:   A GitHub App was uninstalled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`, `repository_selection`, `topic`

Reference
:   [Reviewing and modifying installed GitHub Apps](/apps/using-github-apps/reviewing-and-modifying-installed-github-apps#blocking-access)

`integration_installation.repositories_added`
:   Repositories were added to a GitHub App.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`, `repositories_added`, `repositories_added_names`, `repository_selection`, `topic`, `user_programmatic_access_name`

Reference
:   [Reviewing and modifying installed GitHub Apps](/apps/using-github-apps/reviewing-and-modifying-installed-github-apps#modifying-repository-access)

`integration_installation.repositories_removed`
:   Repositories were removed from a GitHub App.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`, `repositories_removed`, `repositories_removed_names`, `repository_selection`, `topic`

Reference
:   [Reviewing and modifying installed GitHub Apps](/apps/using-github-apps/reviewing-and-modifying-installed-github-apps#modifying-repository-access)

`integration_installation.suspend`
:   A GitHub App was suspended.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`, `repository_selection`

Reference
:   [Reviewing and modifying installed GitHub Apps](/apps/using-github-apps/reviewing-and-modifying-installed-github-apps#blocking-access)

`integration_installation.unsuspend`
:   A GitHub App was unsuspended.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `integration`, `name`, `operation_type`, `repository_selection`

Reference
:   [Reviewing and modifying installed GitHub Apps](/apps/using-github-apps/reviewing-and-modifying-installed-github-apps#blocking-access)

`integration_installation.version_updated`
:   Permissions for a GitHub App were updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `application_client_id`, `created_at`, `events_added`, `events_removed`, `events_unchanged`, `integration`, `name`, `operation_type`, `repository_selection`

Reference
:   [Approving updated permissions for a GitHub App](/apps/using-github-apps/approving-updated-permissions-for-a-github-app)

### [issue\_dependencies](#issue_dependencies)

`issue_dependencies.blocked_by_add`
:   An issue was marked as blocked by another issue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

`issue_dependencies.blocked_by_remove`
:   The blocked by relationship between an issue and another issue was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

`issue_dependencies.blocking_add`
:   An issue was marked as blocking another issue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

`issue_dependencies.blocking_remove`
:   The blocking relationship between an issue and another issue was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

### [marketplace\_agreement\_signature](#marketplace_agreement_signature)

`marketplace_agreement_signature.create`
:   The GitHub Marketplace Developer Agreement was signed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

### [marketplace\_listing](#marketplace_listing)

`marketplace_listing.approve`
:   A listing was approved for inclusion in GitHub Marketplace.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `marketplace_listing`, `oauth_application`, `oauth_application_id`, `operation_type`, `primary_category`, `secondary_category`

`marketplace_listing.change_category`
:   A category for a listing for an app in GitHub Marketplace was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `marketplace_listing`, `operation_type`, `primary_category`, `secondary_category`

`marketplace_listing.create`
:   A listing for an app in GitHub Marketplace was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `marketplace_listing`, `oauth_application`, `oauth_application_id`, `operation_type`, `primary_category`, `secondary_category`

`marketplace_listing.delist`
:   A listing was removed from GitHub Marketplace.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `integration`, `marketplace_listing`, `operation_type`, `primary_category`, `secondary_category`

`marketplace_listing.redraft`
:   A listing was sent back to draft state.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `marketplace_listing`, `oauth_application`, `oauth_application_id`, `operation_type`, `primary_category`, `secondary_category`

`marketplace_listing.reject`
:   A listing was not accepted for inclusion in GitHub Marketplace.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `marketplace_listing`, `oauth_application`, `oauth_application_id`, `operation_type`, `primary_category`, `secondary_category`

### [mcp\_registry](#mcp_registry)

`mcp_registry.allowlist_add_server`
:   A server was added to an MCP registry allowlist.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `server_id`, `server_name`

`mcp_registry.allowlist_assign`
:   An MCP registry allowlist was assigned to an organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `assignment_type`

`mcp_registry.allowlist_create`
:   An MCP registry allowlist was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_description`, `allowlist_id`, `allowlist_name`

`mcp_registry.allowlist_delete`
:   An MCP registry allowlist was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `allowlist_name`

`mcp_registry.allowlist_remove_assignment`
:   An MCP registry allowlist assignment was removed from an organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `assignment_type`

`mcp_registry.allowlist_remove_server`
:   A server was removed from an MCP registry allowlist.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `server_id`, `server_name`

`mcp_registry.allowlist_set_server_entries`
:   Entries were set for a server in an MCP registry allowlist.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `entries`, `server_id`

`mcp_registry.allowlist_update`
:   An MCP registry allowlist was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `allowlist_id`, `allowlist_name`, `old_allowlist_name`

`mcp_registry.settings_update`
:   An MCP policy setting for the business was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `block_local_servers`, `mcp_policy`, `old_block_local_servers`, `old_mcp_policy`

### [merge\_queue](#merge_queue)

`merge_queue.pull_request_dequeued`
:   A pull request was removed from a merge queue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

`merge_queue.pull_request_queue_jump`
:   A pull request was moved ahead in a merge queue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

`merge_queue.queue_cleared`
:   A merge queue was cleared.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`

`merge_queue.update_settings`
:   The settings for a merge queue were updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `check_response_timeout_minutes`, `created_at`, `max_entries_to_build`, `max_entries_to_merge`, `merge_method`, `merging_strategy`, `min_entries_to_merge`, `min_entries_to_merge_wait_minutes`, `operation_type`, `public_repo`

### [migration](#migration)

`migration.create`
:   A migration file was created for transferring data from a source location (such as a GitHub.com organization or a GitHub Enterprise Server instance) to a target GitHub Enterprise Server instance.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`

### [oauth\_access](#oauth_access)

`oauth_access.create`
:   An OAuth access token was generated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `oauth_application_id`, `oauth_application_name`, `operation_type`, `topic`, `user_programmatic_access_name`

Reference
:   [Authorizing OAuth apps](/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps), [Managing your personal access tokens](/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token)

`oauth_access.destroy`
:   An OAuth access token was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `explanation`, `integration`, `oauth_application_id`, `oauth_application_name`, `operation_type`, `topic`, `user_programmatic_access_name`

Reference
:   [Authorizing OAuth apps](/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)

`oauth_access.regenerate`
:   An OAuth access token was regenerated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `oauth_application_id`, `oauth_application_name`, `operation_type`, `topic`, `user_programmatic_access_name`

`oauth_access.revoke`
:   An OAuth access token was revoked.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `explanation`, `operation_type`

`oauth_access.update`
:   An OAuth access token was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

### [oauth\_application](#oauth_application)

`oauth_application.create`
:   An OAuth application was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.destroy`
:   An OAuth application was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.generate_client_secret`
:   An OAuth application's secret key was generated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.remove_client_secret`
:   An OAuth application's secret key was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.reset_secret`
:   The secret key for an OAuth application was reset.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.revoke_all_tokens`
:   All user tokens for an OAuth application were requested to be revoked.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.revoke_tokens`
:   Token(s) for an OAuth application were revoked.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.transfer`
:   An OAuth application was transferred from one account to another.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

`oauth_application.update_token_expiration`
:   The token expiration setting for an OAuth application was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application`, `oauth_application_id`, `operation_type`

Reference
:   [Authenticating to the REST API with an OAuth app](/apps/oauth-apps/building-oauth-apps/authenticating-to-the-rest-api-with-an-oauth-app#registering-your-app)

### [oauth\_authorization](#oauth_authorization)

`oauth_authorization.create`
:   An authorization for an OAuth application was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `oauth_application_id`, `oauth_application_name`, `operation_type`, `topic`, `user_programmatic_access_name`

Reference
:   [Authorizing OAuth apps](/apps/oauth-apps/using-oauth-apps/authorizing-oauth-apps)

`oauth_authorization.destroy`
:   An authorization for an OAuth application was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `explanation`, `integration`, `oauth_application_id`, `oauth_application_name`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Reviewing and revoking authorization of GitHub Apps](/apps/using-github-apps/reviewing-your-authorized-integrations)

`oauth_authorization.update`
:   An authorization for an OAuth application was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `oauth_application_name`, `operation_type`, `topic`

Reference
:   [Authorizing OAuth apps](/apps/oauth-apps/using-oauth-apps/authorizing-oauth-apps)

### [org](#org)

`org.add_member`
:   A user joined an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `invitation_id`, `oauth_application_id`, `operation_type`, `permission`, `user_programmatic_access_name`

`org.add_outside_collaborator`
:   An outside collaborator was added to a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `invitee`, `inviter`, `oauth_application_id`, `operation_type`, `permission`, `public_repo`

`org.advanced_security_disabled_for_new_repos`
:   GitHub Advanced Security was disabled for new repositories in an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`org.advanced_security_disabled_on_all_repos`
:   GitHub Advanced Security was disabled for all repositories in an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

`org.advanced_security_enabled_for_new_repos`
:   GitHub Advanced Security was enabled for new repositories in an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`org.advanced_security_enabled_on_all_repos`
:   GitHub Advanced Security was enabled for all repositories in an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

`org.remove_member`
:   A member was removed from an organization, either manually or due to a two-factor authentication requirement.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`org.security_center_export_code_scanning_metrics`
:   A CSV export was requested on the CodeQL pull request alerts page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `end_date`, `filename`, `operation_type`, `query`, `requested_at`, `start_date`

`org.security_center_export_coverage`
:   A CSV export was requested on the Coverage page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `filename`, `operation_type`, `query`, `requested_at`

`org.security_center_export_overview_dashboard`
:   A CSV export was requested on the Overview Dashboard page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `end_date`, `filename`, `operation_type`, `query`, `requested_at`, `start_date`

`org.security_center_export_risk`
:   A CSV export was requested on the Risk page.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `filename`, `operation_type`, `query`, `requested_at`

`org.set_actions_cache_retention_policy`
:   The cache retention policy for GitHub Actions was set for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   </organizations/managing-organization-settings/managing-github-actions-settings-for-your-organization>

`org.set_actions_cache_storage_policy`
:   The cache storage policy for GitHub Actions was set for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   </organizations/managing-organization-settings/managing-github-actions-settings-for-your-organization>

`org.set_actions_fork_pr_approvals_policy`
:   The setting for requiring approvals for workflows from public forks was changed for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `policy`, `user_programmatic_access_name`

Reference
:   [Disabling or limiting GitHub Actions for your organization](/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization#requiring-approval-for-workflows-from-public-forks)

`org.set_actions_private_fork_pr_approvals_policy`
:   The policy for requiring approval for fork pull request workflows from collaborators without write access to private repos was changed for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `policy`, `user_programmatic_access_name`

Reference
:   [Disabling or limiting GitHub Actions for your organization](/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization#enabling-workflows-for-private-repository-forks)

`org.set_actions_retention_limit`
:   The retention period for GitHub Actions artifacts and logs in an organization was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `limit`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Configuring the retention period for checks, workflow runs, commit statuses, artifacts, and logs in your organization](/organizations/managing-organization-settings/configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-organization)

`org.set_default_workflow_permissions`
:   The default permissions granted to the GITHUB\_TOKEN when running workflows were changed for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `default_workflow_permissions_value`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Disabling or limiting GitHub Actions for your organization](/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization#setting-the-permissions-of-the-github_token-for-your-organization)

`org.set_fork_pr_workflows_policy`
:   The policy for workflows on private repository forks was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `policy`, `user_programmatic_access_name`

Reference
:   [Disabling or limiting GitHub Actions for your organization](/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization#enabling-workflows-for-private-repository-forks)

`org.set_workflow_permission_can_approve_pr`
:   The policy for allowing GitHub Actions to create and approve pull requests was changed for an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`, `workflow_permission_can_approve_pr_value`

Reference
:   [Disabling or limiting GitHub Actions for your organization](/organizations/managing-organization-settings/disabling-or-limiting-github-actions-for-your-organization#preventing-github-actions-from-creating-or-approving-pull-requests)

`org.update_member`
:   A person's role was changed from owner to member or member to owner.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `old_permission`, `operation_type`, `permission`, `user_programmatic_access_name`

`org.update_member_repository_creation_permission`
:   The create repository permission for organization members was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `permission`, `user_programmatic_access_name`, `visibility`

`org.update_member_repository_invitation_permission`
:   An organization owner changed the policy setting for organization members inviting outside collaborators to repositories.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `permission`

Reference
:   [Setting permissions for adding outside collaborators](/organizations/managing-organization-settings/setting-permissions-for-adding-outside-collaborators)

### [pages\_protected\_domain](#pages_protected_domain)

`pages_protected_domain.create`
:   A GitHub Pages verified domain was created for an organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `domain`, `operation_type`, `owner`, `owner_type`, `state`

Reference
:   [Verifying your custom domain for GitHub Pages](/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)

`pages_protected_domain.delete`
:   A GitHub Pages verified domain was deleted from an organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `domain`, `operation_type`, `owner`, `owner_type`, `state`

Reference
:   [Verifying your custom domain for GitHub Pages](/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)

`pages_protected_domain.verify`
:   A GitHub Pages domain was verified for an organization or enterprise.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `domain`, `operation_type`, `owner`, `owner_type`, `state`

Reference
:   [Verifying your custom domain for GitHub Pages](/pages/configuring-a-custom-domain-for-your-github-pages-site/verifying-your-custom-domain-for-github-pages)

### [passkey](#passkey)

`passkey.register`
:   A new passkey was added.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `nickname`, `operation_type`

`passkey.remove`
:   A new passkey was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `nickname`, `operation_type`

### [payment\_method](#payment_method)

`payment_method.create`
:   A new payment method was added, such as a new credit card or PayPal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

`payment_method.remove`
:   A payment method was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

`payment_method.update`
:   An existing payment method was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

### [personal\_access\_token](#personal_access_token)

`personal_access_token.access_granted`
:   A fine-grained personal access token was granted access to resources.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `repositories`, `repository_selection`, `user_programmatic_access_id`, `user_programmatic_access_name`

Reference
:   [Managing requests for personal access tokens in your organization](/organizations/managing-programmatic-access-to-your-organization/managing-requests-for-personal-access-tokens-in-your-organization)

`personal_access_token.access_revoked`
:   A fine-grained personal access token was revoked. The token can still read public organization resources.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `repositories`, `repository_selection`, `user_programmatic_access_id`, `user_programmatic_access_name`

Reference
:   [Reviewing and revoking personal access tokens in your organization](/organizations/managing-programmatic-access-to-your-organization/reviewing-and-revoking-personal-access-tokens-in-your-organization)

`personal_access_token.create`
:   Triggered when you create a fine-grained personal access token.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `repository_selection`, `user_programmatic_access_name`

`personal_access_token.credential_regenerated`
:   Triggered when you regenerate a fine-grained personal access token.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `user_programmatic_access_name`

`personal_access_token.credential_revoked`
:   A fine-grained personal access token was revoked by GitHub Advanced Security.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `explanation`, `operation_type`, `user_programmatic_access_name`

Reference
:   [GitHub security features](/code-security/getting-started/github-security-features#secret-scanning-alerts-for-users)

`personal_access_token.destroy`
:   Triggered when you delete a fine-grained personal access token.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `explanation`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`personal_access_token.request_cancelled`
:   A pending request for a fine-grained personal access token to access organization resources was canceled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `repository_selection`, `user_programmatic_access_name`, `user_programmatic_access_request_id`

`personal_access_token.request_created`
:   Triggered when a fine-grained personal access token was created to access organization resources and the organization requires approval before the token can access organization resources.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `repositories`, `repository_selection`, `user_programmatic_access_id`, `user_programmatic_access_name`, `user_programmatic_access_request_id`

Reference
:   [Managing requests for personal access tokens in your organization](/organizations/managing-programmatic-access-to-your-organization/managing-requests-for-personal-access-tokens-in-your-organization)

`personal_access_token.request_denied`
:   A request for a fine-grained personal access token to access organization resources was denied.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `repository_selection`, `user_programmatic_access_name`, `user_programmatic_access_request_id`

Reference
:   [Managing requests for personal access tokens in your organization](/organizations/managing-programmatic-access-to-your-organization/managing-requests-for-personal-access-tokens-in-your-organization)

`personal_access_token.update`
:   A fine-grained personal access token was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `pat_field_changed`, `repository_selection`, `user_programmatic_access_name`

Reference
:   [Managing your personal access tokens](/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens#fine-grained-personal-access-tokens)

### [profile\_picture](#profile_picture)

`profile_picture.update`
:   A profile picture was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `marketplace_listing`, `oauth_application`, `oauth_application_id`, `operation_type`, `owner`, `team`

Reference
:   [Personalize your profile](/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/personalizing-your-profile)

### [project](#project)

`project.access`
:   A project board visibility was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`project.close`
:   A project board was closed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `project_id`, `project_kind`, `project_name`, `public_project`, `user_programmatic_access_name`

Reference
:   [Planning and tracking with Projects](/issues/organizing-your-work-with-project-boards/managing-project-boards/closing-a-project-board)

`project.create`
:   A project board was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`project.delete`
:   A project board was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `public_repo`

`project.link`
:   A repository was linked to a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`project.open`
:   A project board was reopened.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `project_id`, `project_kind`, `project_name`, `public_project`, `user_programmatic_access_name`

Reference
:   [Planning and tracking with Projects](/issues/organizing-your-work-with-project-boards/managing-project-boards/reopening-a-closed-project-board)

`project.rename`
:   A project board was renamed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `old_name`, `operation_type`

`project.unlink`
:   A repository was unlinked from a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`project.update_org_permission`
:   The project's base-level permission for all organization members was changed or removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`project.update_team_permission`
:   A team's project board permission level was changed or when a team was added or removed from a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `team`

`project.update_user_permission`
:   A user was added to or removed from a project board or had their permission level changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`project.visibility_private`
:   A project's visibility was changed from public to private.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `project_id`, `project_kind`, `project_name`, `public_project`, `user_programmatic_access_name`

`project.visibility_public`
:   A project's visibility was changed from private to public.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `project_id`, `project_kind`, `project_name`, `public_project`, `user_programmatic_access_name`

### [project\_collaborator](#project_collaborator)

`project_collaborator.add`
:   A collaborator was added to a project.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `collaborator`, `collaborator_type`, `created_at`, `old_project_role`, `operation_type`, `project_id`, `project_name`, `project_role`, `public_project`

`project_collaborator.remove`
:   A collaborator was removed from a project.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `collaborator`, `collaborator_type`, `created_at`, `old_project_role`, `operation_type`, `project_id`, `project_name`, `project_role`, `public_project`

`project_collaborator.update`
:   A project collaborator's permission level was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `collaborator`, `collaborator_type`, `created_at`, `old_project_role`, `operation_type`, `project_id`, `project_name`, `project_role`, `public_project`

### [project\_field](#project_field)

`project_field.create`
:   A field was created in a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Understanding fields](/issues/planning-and-tracking-with-projects/understanding-fields)

`project_field.delete`
:   A field was deleted in a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `topic`, `user_programmatic_access_name`

Reference
:   [Deleting custom fields](/issues/planning-and-tracking-with-projects/understanding-fields/deleting-custom-fields)

### [project\_view](#project_view)

`project_view.create`
:   A view was created in a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing your views](/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views)

`project_view.delete`
:   A view was deleted in a project board.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Managing your views](/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/managing-your-views)

### [protected\_branch](#protected_branch)

`protected_branch.update_merge_queue_enforcement_level`
:   Enforcement of the merge queue was modified for a branch.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `merge_queue_enforcement_level`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [About protected branches](/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-merge-queue)

### [public\_key](#public_key)

`public_key.create`
:   An SSH key was added to a user account or a deploy key was added to a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `read_only`, `title`, `user_programmatic_access_name`

Reference
:   [Adding a new SSH key to your GitHub account](/authentication/connecting-to-github-with-ssh/adding-a-new-ssh-key-to-your-github-account)

`public_key.delete`
:   An SSH key was removed from a user account or a deploy key was removed from a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `explanation`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `read_only`, `title`, `user_programmatic_access_name`

Reference
:   [Reviewing your SSH keys](/authentication/keeping-your-account-and-data-secure/reviewing-your-ssh-keys)

`public_key.unverification_failure`
:   A user account's SSH key or a repository's deploy key was unable to be unverified.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `fingerprint`, `key`, `operation_type`, `public_repo`, `read_only`, `title`

Reference
:   [Managing deploy keys](/authentication/connecting-to-github-with-ssh/managing-deploy-keys#deploy-keys)

`public_key.unverify`
:   A user account's SSH key or a repository's deploy key was unverified.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `explanation`, `fingerprint`, `key`, `operation_type`, `public_repo`, `read_only`, `title`

Reference
:   [Managing deploy keys](/authentication/connecting-to-github-with-ssh/managing-deploy-keys#deploy-keys)

`public_key.update`
:   A user account's SSH key or a repository's deploy key was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `read_only`, `title`, `user_programmatic_access_name`

Reference
:   [Managing deploy keys](/authentication/connecting-to-github-with-ssh/managing-deploy-keys#deploy-keys)

`public_key.verification_failure`
:   A user account's SSH key or a repository's deploy key was unable to be verified.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `read_only`, `title`, `user_programmatic_access_name`

Reference
:   [Managing deploy keys](/authentication/connecting-to-github-with-ssh/managing-deploy-keys#deploy-keys)

`public_key.verify`
:   A user account's SSH key or a repository's deploy key was verified.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `fingerprint`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `read_only`, `title`, `user_programmatic_access_name`

Reference
:   [Managing deploy keys](/authentication/connecting-to-github-with-ssh/managing-deploy-keys#deploy-keys)

### [repo](#repo)

`repo.access`
:   The visibility of a repository changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `previous_visibility`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Setting repository visibility](/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility)

`repo.actions_enabled`
:   GitHub Actions was enabled for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `integration`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `repository_selection`, `topic`, `user_programmatic_access_name`

Reference
:   [Reviewing the audit log for your organization](/organizations/keeping-your-organization-secure/managing-security-settings-for-your-organization/reviewing-the-audit-log-for-your-organization#using-the-audit-log-api)

`repo.add_member`
:   A collaborator was added to a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `permission`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Inviting collaborators to a personal repository](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/inviting-collaborators-to-a-personal-repository)

`repo.add_topic`
:   A topic was added to a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`

Reference
:   [Classifying your repository with topics](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)

`repo.advanced_security_disabled`
:   GitHub Advanced Security was disabled for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing security and analysis settings for your repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository)

`repo.advanced_security_enabled`
:   GitHub Advanced Security was enabled for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing security and analysis settings for your repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-security-and-analysis-settings-for-your-repository)

`repo.archived`
:   A repository was archived.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Archiving a GitHub repository](/repositories/archiving-a-github-repository)

`repo.change_merge_setting`
:   Pull request merge options were changed for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

`repo.code_scanning_analysis_deleted`
:   Code scanning analysis for a repository was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `category`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `tool`, `user_programmatic_access_name`

Reference
:   [REST API endpoints for code scanning](/rest/code-scanning#delete-a-code-scanning-analysis-from-a-repository)

`repo.code_scanning_configuration_for_branch_deleted`
:   A code scanning configuration for a branch of a repository was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `branch`, `category`, `created_at`, `operation_type`, `public_repo`, `tool`

Reference
:   [Resolving code scanning alerts](/code-security/code-scanning/managing-code-scanning-alerts/managing-code-scanning-alerts-for-your-repository#removing-stale-configurations-and-alerts-from-a-branch)

`repo.config.disable_collaborators_only`
:   The interaction limit for collaborators only was disabled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`

Reference
:   [Limiting interactions in your repository](/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository)

`repo.config.disable_contributors_only`
:   The interaction limit for prior contributors only was disabled in a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`

Reference
:   [Limiting interactions in your repository](/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository)

`repo.config.disable_sockpuppet_disallowed`
:   The interaction limit for existing users only was disabled in a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`

Reference
:   [Limiting interactions in your repository](/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository)

`repo.config.enable_collaborators_only`
:   The interaction limit for collaborators only was enabled in a repository Users that are not collaborators or organization members were unable to interact with a repository for a set duration.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Limiting interactions in your repository](/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository)

`repo.config.enable_contributors_only`
:   The interaction limit for prior contributors only was enabled in a repository Users that are not prior contributors, collaborators or organization members were unable to interact with a repository for a set duration.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`

Reference
:   [Limiting interactions in your repository](/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository)

`repo.config.enable_sockpuppet_disallowed`
:   The interaction limit for existing users was enabled in a repository New users aren't able to interact with a repository for a set duration Existing users of the repository, contributors, collaborators or organization members are able to interact with a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Limiting interactions in your repository](/communities/moderating-comments-and-conversations/limiting-interactions-in-your-repository)

`repo.configure_self_hosted_jit_runner`
:   A new just-in-time GitHub Actions self-hosted runner was configured

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [REST API endpoints for self-hosted runners](/rest/actions/self-hosted-runners#create-configuration-for-a-just-in-time-runner-for-a-repository)

`repo.create`
:   A repository was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `request_category`, `request_method`, `user_programmatic_access_name`, `visibility`

Reference
:   [Creating a new repository](/repositories/creating-and-managing-repositories/creating-a-new-repository)

`repo.create_actions_secret`
:   A GitHub Actions secret was created for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Using secrets in GitHub Actions](/actions/security-guides/using-secrets-in-github-actions#creating-secrets-for-a-repository)

`repo.create_actions_variable`
:   A GitHub Actions variable was created for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Store information in variables](/actions/learn-github-actions/variables#creating-configuration-variables-for-a-repository)

`repo.create_integration_secret`
:   A Codespaces or Dependabot secret was created for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `integration`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

`repo.destroy`
:   A repository was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `request_category`, `request_method`, `user_programmatic_access_name`, `visibility`

Reference
:   [Deleting a repository](/repositories/creating-and-managing-repositories/deleting-a-repository)

`repo.pages_cname`
:   A GitHub Pages custom domain was modified in a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `cname`, `created_at`, `oauth_application_id`, `old_cname`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_create`
:   A GitHub Pages site was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_destroy`
:   A GitHub Pages site was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_https_redirect_disabled`
:   HTTPS redirects were disabled for a GitHub Pages site.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_https_redirect_enabled`
:   HTTPS redirects were enabled for a GitHub Pages site.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_private`
:   A GitHub Pages site visibility was changed to private.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_public`
:   A GitHub Pages site visibility was changed to public.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.pages_soft_delete`
:   A GitHub Pages site was soft-deleted because its owner's plan changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `visibility`

`repo.pages_soft_delete_restore`
:   A GitHub Pages site that was previously soft-deleted was restored.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

`repo.pages_source`
:   A GitHub Pages source was modified.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.register_self_hosted_runner`
:   A new self-hosted runner was registered.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`

Reference
:   [Adding self-hosted runners](/actions/hosting-your-own-runners/managing-self-hosted-runners/adding-self-hosted-runners#adding-a-self-hosted-runner-to-a-repository)

`repo.remove_actions_secret`
:   A GitHub Actions secret was deleted for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Using secrets in GitHub Actions](/actions/security-guides/using-secrets-in-github-actions#creating-secrets-for-a-repository)

`repo.remove_actions_variable`
:   A GitHub Actions variable was deleted for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Store information in variables](/actions/learn-github-actions/variables#creating-configuration-variables-for-a-repository)

`repo.remove_integration_secret`
:   A Codespaces or Dependabot secret was deleted for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `integration`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

`repo.remove_member`
:   A collaborator was removed from a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Removing a collaborator from a personal repository](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/removing-a-collaborator-from-a-personal-repository)

`repo.remove_self_hosted_runner`
:   A self-hosted runner was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Removing self-hosted runners](/actions/hosting-your-own-runners/managing-self-hosted-runners/removing-self-hosted-runners#removing-a-runner-from-a-repository)

`repo.remove_topic`
:   A topic was removed from a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`

`repo.rename`
:   A repository was renamed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `old_name`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Renaming a repository](/repositories/creating-and-managing-repositories/renaming-a-repository)

`repo.set_actions_cache_retention_policy`
:   The cache retention policy for GitHub Actions was set for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)

`repo.set_actions_cache_storage_policy`
:   The cache storage policy for GitHub Actions was set for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository)

`repo.set_actions_fork_pr_approvals_policy`
:   The setting for requiring approvals for workflows from public forks was changed for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `policy`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#configuring-required-approval-for-workflows-from-public-forks)

`repo.set_actions_private_fork_pr_approvals_policy`
:   The policy for requiring approval for fork pull request workflows from collaborators without write access to private repos was changed for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `policy`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#enabling-workflows-for-forks-of-private-repositories)

`repo.set_actions_retention_limit`
:   The retention period for GitHub Actions artifacts and logs in a repository was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `limit`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#configuring-the-retention-period-for-github-actions-artifacts-and-logs-in-your-repository)

`repo.set_default_workflow_permissions`
:   The default permissions granted to the GITHUB\_TOKEN when running workflows were changed for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `default_workflow_permissions_value`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#setting-the-permissions-of-the-github_token-for-your-repository)

`repo.set_fork_pr_workflows_policy`
:   Triggered when the policy for workflows on private repository forks is changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `policy`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#enabling-workflows-for-private-repository-forks)

`repo.set_workflow_permission_can_approve_pr`
:   The policy for allowing GitHub Actions to create and approve pull requests was changed for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`, `workflow_permission_can_approve_pr_value`

Reference
:   [Managing GitHub Actions settings for a repository](/repositories/managing-your-repositorys-settings-and-features/enabling-features-for-your-repository/managing-github-actions-settings-for-a-repository#preventing-github-actions-from-creating-or-approving-pull-requests)

`repo.staff_unlock`
:   An enterprise owner or GitHub staff (with permission from a repository administrator) temporarily unlocked the repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`

`repo.temporary_access_granted`
:   Temporary access was enabled for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`

Reference
:   [Accessing user-owned repositories in your enterprise](/admin/user-management/managing-repositories-in-your-enterprise/accessing-user-owned-repositories-in-your-enterprise)

`repo.transfer`
:   A user accepted a request to receive a transferred repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `old_user`, `operation_type`, `owner`, `public_repo`, `repo_was`, `visibility`

Reference
:   [Transferring a repository](/repositories/creating-and-managing-repositories/transferring-a-repository)

`repo.transfer_outgoing`
:   A repository was transferred to another repository network.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `new_nwo`, `oauth_application_id`, `operation_type`, `public_repo`, `visibility`

`repo.transfer_start`
:   A user sent a request to transfer a repository to another user or organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `visibility`

`repo.unarchived`
:   A repository was unarchived.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Archiving a GitHub repository](/repositories/archiving-a-github-repository)

`repo.update_actions_access_settings`
:   The setting to control how a repository was used by GitHub Actions workflows in other repositories was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `old_policy`, `operation_type`, `policy`, `visibility`

`repo.update_actions_secret`
:   A GitHub Actions secret was updated for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Using secrets in GitHub Actions](/actions/security-guides/using-secrets-in-github-actions#creating-secrets-for-a-repository)

`repo.update_actions_settings`
:   A repository administrator changed GitHub Actions policy settings for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `new_policy`, `oauth_application_id`, `old_policy`, `operation_type`, `public_repo`, `updated_access_policy`, `updated_allowed_types`, `updated_github_owned_allowed`, `updated_patterns`, `updated_verified_allowed`, `user_programmatic_access_name`, `visibility`

`repo.update_actions_variable`
:   A GitHub Actions variable was updated for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

Reference
:   [Store information in variables](/actions/learn-github-actions/variables#creating-configuration-variables-for-a-repository)

`repo.update_default_branch`
:   The default branch for a repository was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `topic`, `user_programmatic_access_name`, `visibility`

`repo.update_integration_secret`
:   A Codespaces or Dependabot secret was updated for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `integration`, `key`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

`repo.update_member`
:   A user's permission to a repository was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `new_repo_base_role`, `new_repo_permission`, `oauth_application_id`, `old_base_role`, `old_permission`, `old_repo_base_role`, `old_repo_permission`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `visibility`

### [repository\_image](#repository_image)

`repository_image.create`
:   An image to represent a repository was uploaded.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `content_type`, `created_at`, `operation_type`, `public_repo`

`repository_image.destroy`
:   An image to represent a repository was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `content_type`, `created_at`, `operation_type`, `public_repo`

### [repository\_invitation](#repository_invitation)

`repository_invitation.accept`
:   An invitation to join a repository was accepted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `invitee`, `inviter`, `oauth_application_id`, `operation_type`, `public_repo`

`repository_invitation.cancel`
:   An invitation to join a repository was canceled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `invitee`, `inviter`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

`repository_invitation.create`
:   An invitation to join a repository was sent.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `invitee`, `inviter`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

`repository_invitation.reject`
:   An invitation to join a repository was declined.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `invitee`, `inviter`, `oauth_application_id`, `operation_type`, `public_repo`

### [repository\_ruleset](#repository_ruleset)

`repository_ruleset.create`
:   A repository ruleset was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `ruleset_bypass_actors`, `ruleset_conditions`, `ruleset_enforcement`, `ruleset_id`, `ruleset_name`, `ruleset_rules`, `ruleset_source_type`, `user_programmatic_access_name`

Reference
:   [Creating rulesets for a repository](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/creating-rulesets-for-a-repository)

`repository_ruleset.destroy`
:   A repository ruleset was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `ruleset_bypass_actors`, `ruleset_conditions`, `ruleset_enforcement`, `ruleset_id`, `ruleset_name`, `ruleset_rules`, `ruleset_source_type`, `user_programmatic_access_name`

Reference
:   [Managing rulesets for a repository](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository#deleting-a-ruleset)

`repository_ruleset.update`
:   A repository ruleset was edited.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `old_name`, `operation_type`, `public_repo`, `ruleset_bypass_actors_added`, `ruleset_bypass_actors_deleted`, `ruleset_bypass_actors_updated`, `ruleset_conditions_added`, `ruleset_conditions_deleted`, `ruleset_conditions_updated`, `ruleset_enforcement`, `ruleset_id`, `ruleset_name`, `ruleset_old_enforcement`, `ruleset_old_name`, `ruleset_rules_added`, `ruleset_rules_deleted`, `ruleset_rules_updated`, `ruleset_source_type`, `user_programmatic_access_name`

Reference
:   [Managing rulesets for a repository](/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/managing-rulesets-for-a-repository#editing-a-ruleset)

### [sandbox](#sandbox)

`sandbox.add_port`
:   A forwarded port was added to a sandbox.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

`sandbox.create`
:   A sandbox was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

`sandbox.delete`
:   A sandbox was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

`sandbox.generate_token`
:   A token was generated for a sandbox.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

`sandbox.remove_port`
:   A forwarded port was removed from a sandbox.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

`sandbox.resume`
:   A sandbox was resumed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

`sandbox.stop`
:   A sandbox was stopped.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sandbox_id`

### [security\_key](#security_key)

`security_key.register`
:   A security key was registered for an account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`security_key.remove`
:   A security key was removed from an account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

### [social\_identity](#social_identity)

`social_identity.linked`
:   A user linked a social identity to their account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`social_identity.unlinked`
:   A user unlinked a social identity from their account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`social_identity.unlinked_all`
:   A user unlinked all social identities from their account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

### [sponsors](#sponsors)

`sponsors.agreement_sign`
:   A GitHub Sponsors agreement was signed on behalf of an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sponsors_listing_id`

`sponsors.custom_amount_settings_change`
:   Custom amounts for GitHub Sponsors were enabled or disabled, or the suggested custom amount was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sponsors_listing_id`

Reference
:   [Managing your sponsorship tiers](/sponsors/receiving-sponsorships-through-github-sponsors/managing-your-sponsorship-tiers)

`sponsors.fiscal_host_change`
:   The fiscal host for a GitHub Sponsors listing was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `sponsors_listing_id`

`sponsors.repo_funding_links_file_action`
:   The FUNDING file in a repository was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `topic`, `visibility`

Reference
:   [Displaying a sponsor button in your repository](/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)

`sponsors.sponsor_sponsorship_cancel`
:   A sponsorship was canceled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Downgrading a sponsorship](/billing/managing-billing-for-github-sponsors/downgrading-a-sponsorship)

`sponsors.sponsor_sponsorship_create`
:   A sponsorship was created, by sponsoring an account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [About sponsorships, fees, and taxes](/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes)

`sponsors.sponsor_sponsorship_payment_complete`
:   After you sponsor an account and a payment has been processed, the sponsorship payment was marked as complete.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [About sponsorships, fees, and taxes](/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes)

`sponsors.sponsor_sponsorship_preference_change`
:   The option to receive email updates from a sponsored account was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Managing your sponsorship](/sponsors/sponsoring-open-source-contributors/managing-your-sponsorship)

`sponsors.sponsor_sponsorship_tier_change`
:   A sponsorship was upgraded or downgraded.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `active`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Upgrading a sponsorship](/billing/managing-billing-for-github-sponsors/upgrading-a-sponsorship), [Downgrading a sponsorship](/billing/managing-billing-for-github-sponsors/downgrading-a-sponsorship)

`sponsors.sponsored_developer_approve`
:   A GitHub Sponsors account was approved.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `sponsors_listing_id`

Reference
:   [Setting up GitHub Sponsors for your personal account](/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account)

`sponsors.sponsored_developer_create`
:   A GitHub Sponsors account was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `sponsors_listing_id`

Reference
:   [Setting up GitHub Sponsors for your personal account](/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account)

`sponsors.sponsored_developer_disable`
:   A GitHub Sponsors account was disabled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `sponsors_listing_id`

`sponsors.sponsored_developer_profile_update`
:   The profile for GitHub Sponsors account was edited.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `sponsors_listing_id`

Reference
:   [Editing your profile details for GitHub Sponsors](/sponsors/receiving-sponsorships-through-github-sponsors/editing-your-profile-details-for-github-sponsors)

`sponsors.sponsored_developer_redraft`
:   A GitHub Sponsors account was returned to draft state from approved state.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `sponsors_listing_id`

`sponsors.sponsored_developer_request_approval`
:   An application for GitHub Sponsors was submitted for approval.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `sponsors_listing_id`

Reference
:   [Setting up GitHub Sponsors for your personal account](/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account)

`sponsors.sponsored_developer_tier_description_update`
:   The description for a sponsorship tier was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `sponsors_listing_id`

Reference
:   [Managing your sponsorship tiers](/sponsors/receiving-sponsorships-through-github-sponsors/managing-your-sponsorship-tiers)

`sponsors.sponsored_developer_update_newsletter_send`
:   Triggered when you send an email update to your sponsors.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Contacting your sponsors](/sponsors/receiving-sponsorships-through-github-sponsors/contacting-your-sponsors)

`sponsors.sponsors_patreon_user_create`
:   A Patreon account was linked to a user account for use with GitHub Sponsors.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `patreon_email`, `patreon_username`

Reference
:   [Enabling sponsorships through Patreon](/sponsors/receiving-sponsorships-through-github-sponsors/enabling-sponsorships-through-patreon#linking-your-patreon-account-to-your-github-account)

`sponsors.sponsors_patreon_user_destroy`
:   A Patreon account for use with GitHub Sponsors was unlinked from a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `patreon_email`, `patreon_username`

Reference
:   [Unlinking your Patreon account from GitHub](/sponsors/sponsoring-open-source-contributors/unlinking-your-patreon-account-from-your-github-account)

`sponsors.update_tier_repository`
:   A GitHub Sponsors tier changed access for a repository.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `sponsors_listing_id`

`sponsors.update_tier_welcome_message`
:   The welcome message for a GitHub Sponsors tier for an organization was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `sponsors_listing_id`

`sponsors.waitlist_join`
:   You join the waitlist to join GitHub Sponsors.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `sponsors_listing_id`

Reference
:   [Setting up GitHub Sponsors for your personal account](/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account)

`sponsors.withdraw_agreement_signature`
:   A signature was withdrawn from a GitHub Sponsors agreement that applies to an organization.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `sponsors_listing_id`

### [sub\_issues](#sub_issues)

`sub_issues.parent_issue_add`
:   A parent issue was added to an issue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

`sub_issues.parent_issue_remove`
:   A parent issue was removed from an issue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

`sub_issues.sub_issue_add`
:   A sub-issue was added to an issue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

`sub_issues.sub_issue_remove`
:   A sub-issue was removed from an issue.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `title`, `user_programmatic_access_name`

### [successor\_invitation](#successor_invitation)

`successor_invitation.accept`
:   Triggered when you accept a succession invitation.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

Reference
:   [Maintaining ownership continuity of your personal account's repositories](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/maintaining-ownership-continuity-of-your-personal-accounts-repositories)

`successor_invitation.cancel`
:   Triggered when you cancel a succession invitation.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

Reference
:   [Maintaining ownership continuity of your personal account's repositories](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/maintaining-ownership-continuity-of-your-personal-accounts-repositories)

`successor_invitation.create`
:   Triggered when you create a succession invitation.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

Reference
:   [Maintaining ownership continuity of your personal account's repositories](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/maintaining-ownership-continuity-of-your-personal-accounts-repositories)

`successor_invitation.decline`
:   Triggered when you decline a succession invitation.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Maintaining ownership continuity of your personal account's repositories](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/maintaining-ownership-continuity-of-your-personal-accounts-repositories)

`successor_invitation.revoke`
:   Triggered when you revoke a succession invitation.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`

Reference
:   [Maintaining ownership continuity of your personal account's repositories](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-access-to-your-personal-repositories/maintaining-ownership-continuity-of-your-personal-accounts-repositories)

### [trusted\_device](#trusted_device)

`trusted_device.register`
:   A new trusted device was added.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`trusted_device.remove`
:   A trusted device was removed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

### [two\_factor\_authentication](#two_factor_authentication)

`two_factor_authentication.add_factor`
:   A secondary authentication factor was added to a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Configuring two-factor authentication](/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)

`two_factor_authentication.disabled`
:   Two-factor authentication was disabled for a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Disabling two-factor authentication for your personal account](/authentication/securing-your-account-with-two-factor-authentication-2fa/disabling-two-factor-authentication-for-your-personal-account)

`two_factor_authentication.enabled`
:   Two-factor authentication was enabled for a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Configuring two-factor authentication](/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)

`two_factor_authentication.password_reset_fallback_sms`
:   A one-time password code was sent to a user account fallback phone number.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`two_factor_authentication.recovery_codes_regenerated`
:   Two factor recovery codes were regenerated for a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`two_factor_authentication.remove_factor`
:   A secondary authentication factor was removed from a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Configuring two-factor authentication](/authentication/securing-your-account-with-two-factor-authentication-2fa/configuring-two-factor-authentication)

`two_factor_authentication.sign_in_fallback_sms`
:   A one-time password code was sent to a user account fallback phone number.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`two_factor_authentication.update_fallback`
:   The two-factor authentication fallback for a user account was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

### [user](#user)

`user.add_email`
:   An email address was added to a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `email`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

Reference
:   [Adding an email address to your GitHub account](/account-and-profile/setting-up-and-managing-your-personal-account-on-github/managing-email-preferences/adding-an-email-address-to-your-github-account)

`user.async_delete`
:   An asynchronous job was started to destroy a user account, eventually triggering a user.delete event.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.audit_log_export`
:   Audit log entries were exported.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `query_phrase`

`user.block_user`
:   A user was blocked by another user.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `blocked_user`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.change_password`
:   A user changed their password.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.codespaces_trusted_repo_access_granted`
:   Triggered when you allow the codespaces you create for a repository to access other repositories owned by your personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`

Reference
:   [Managing access to other repositories within your codespace](/codespaces/managing-codespaces-for-your-organization/managing-repository-access-for-your-organizations-codespaces)

`user.codespaces_trusted_repo_access_revoked`
:   Triggered when you disallow the codespaces you create for a repository to access other repositories owned by your personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`, `topic`

Reference
:   [Managing access to other repositories within your codespace](/codespaces/managing-codespaces-for-your-organization/managing-repository-access-for-your-organizations-codespaces)

`user.create`
:   A new user account was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `email`, `oauth_application_id`, `operation_type`

`user.create_integration_secret`
:   A user secret for Codespaces was created.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `key`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`, `visibility`

`user.creation_rate_limit_exceeded`
:   The rate of creation of user accounts, applications, issues, pull requests or other resources exceeded the configured rate limits, or too many users were followed too quickly.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.delete`
:   A user account was destroyed by an asynchronous job.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.demote`
:   A site administrator was demoted to an ordinary user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`

`user.destroy`
:   A user deleted his or her account, triggering user.async\_delete.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`user.disable_collaborators_only`
:   The interaction limit for collaborators only was disabled for a personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.disable_contributors_only`
:   The interaction limit for prior contributors only was disabled for a personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`

`user.disable_sockpuppet_disallowed`
:   The interaction limit for existing users only was disabled for a personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.enable_collaborators_only`
:   The interaction limit for collaborators only was enabled for a personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.enable_contributors_only`
:   The interaction limit for prior contributors only was enabled for a personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.enable_sockpuppet_disallowed`
:   The interaction limit for existing users only was enabled for a personal account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.failed_login`
:   A user tried to sign in with an incorrect username, password, or two-factor authentication code.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.forgot_password`
:   A user requested a password reset.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `email`, `operation_type`

Reference
:   [Updating your GitHub access credentials](/authentication/keeping-your-account-and-data-secure/updating-your-github-access-credentials)

`user.hide_private_contributions_count`
:   A user changed the visibility of their private contributions. The number of contributions to private repositories on the user's profile are now hidden.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Manage visibility settings for private contributions](/account-and-profile/setting-up-and-managing-your-github-profile/managing-contribution-settings-on-your-profile/showing-your-private-contributions-and-achievements-on-your-profile)

`user.login`
:   A user signed in.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `passkey_nickname`

`user.logout`
:   A user signed out.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.new_device_used`
:   A user signed in from a new device.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.promote`
:   An ordinary user account was promoted to a site administrator.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `oauth_application_id`, `operation_type`

`user.recreate`
:   A user's account was restored.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `created_at`, `operation_type`

`user.remove_email`
:   An email address was removed from a user account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `email`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.remove_integration_secret`
:   A user secret for Codespaces was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `key`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.rename`
:   A username was changed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `old_login`, `operation_type`

`user.reset_password`
:   A user reset their account password.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.show_private_contributions_count`
:   A user changed the visibility of their private contributions. The number of contributions to private repositories on the user's profile are now shown.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Manage visibility settings for private contributions](/account-and-profile/setting-up-and-managing-your-github-profile/managing-contribution-settings-on-your-profile/showing-your-private-contributions-and-achievements-on-your-profile)

`user.sign_in_from_unrecognized_device`
:   A user signed in from an unrecognized device.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.sign_in_from_unrecognized_device_and_location`
:   A user signed in from an unrecognized device and location.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.suspend`
:   A user account was suspended.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

`user.two_factor_challenge_failure`
:   A 2FA challenge issued for a user account failed.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.two_factor_challenge_success`
:   A 2FA challenge issued for a user account succeeded.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.two_factor_recover`
:   A user used their 2FA recovery codes.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.two_factor_recovery_codes_downloaded`
:   A user downloaded 2FA recovery codes for their account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.two_factor_recovery_codes_printed`
:   A user printed 2FA recovery codes for their account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.two_factor_recovery_codes_viewed`
:   A user viewed 2FA recovery codes for their account.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

`user.two_factor_requested`
:   A user was prompted for a two-factor authentication code.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

Reference
:   [Accessing GitHub using two-factor authentication](/authentication/securing-your-account-with-two-factor-authentication-2fa/accessing-github-using-two-factor-authentication)

`user.unblock_user`
:   A user was unblocked by another user.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `blocked_user`, `created_at`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user.unsuspend`
:   A user account was unsuspended.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`

`user.update_integration_secret`
:   A user secret for Codespaces was updated.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `integration`, `key`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`, `visibility`

### [user\_email](#user_email)

`user_email.confirm_claim`
:   An enterprise managed user claimed an email address.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`

### [user\_status](#user_status)

`user_status.destroy`
:   Triggered when you clear the status on your profile.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `emoji`, `limited_availability`, `message`, `oauth_application_id`, `operation_type`, `user_programmatic_access_name`

`user_status.update`
:   Triggered when you set or change the status on your profile.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `emoji`, `limited_availability`, `message`, `oauth_application_id`, `operation_type`

Reference
:   [Personalize your profile](/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/personalizing-your-profile#setting-a-status)

### [workflows](#workflows)

`workflows.actions_policy_violation`
:   A workflow run produced one or more workflow execution protection policy violations.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `allowed`, `created_at`, `event_name`, `integration_installation_id`, `operation_type`, `public_repo`, `ruleset_ids`, `violations`

`workflows.approve_workflow_job`
:   A workflow job was approved.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `run_number`, `topic`, `user_programmatic_access_name`, `workflow_run_id`

Reference
:   [Reviewing deployments](/actions/managing-workflow-runs/reviewing-deployments)

`workflows.delete_workflow_run`
:   A workflow run was deleted.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `event`, `head_branch`, `head_sha`, `name`, `oauth_application_id`, `operation_type`, `public_repo`, `run_number`, `started_at`, `topic`, `trigger_id`, `user_programmatic_access_name`, `workflow_id`, `workflow_run_id`

Reference
:   [Deleting a workflow run](/actions/managing-workflow-runs/deleting-a-workflow-run)

`workflows.disable_workflow`
:   A workflow was disabled.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `workflow_id`

`workflows.enable_workflow`
:   A workflow was enabled, after previously being disabled by disable\_workflow.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `user_programmatic_access_name`, `workflow_id`

`workflows.pin_workflow`
:   A workflow was pinned.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `workflow_id`

`workflows.reject_workflow_job`
:   A workflow job was rejected.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_agent`, `actor_is_bot`, `created_at`, `oauth_application_id`, `operation_type`, `public_repo`, `run_number`, `user_programmatic_access_name`, `workflow_run_id`

Reference
:   [Reviewing deployments](/actions/managing-workflow-runs/reviewing-deployments)

`workflows.unpin_workflow`
:   A workflow was unpinned after previously being pinned.

Fields
:   `@timestamp`, `_document_id`, `action`, `actor`, `actor_id`, `business`, `business_id`, `hashed_token`, `org`, `org_id`, `programmatic_access_type`, `repo`, `repo_id`, `repository`, `repository_id`, `request_access_security_header`, `request_id`, `token_id`, `token_scopes`, `user`, `user_id`, `user_agent`, `actor_is_bot`, `created_at`, `operation_type`, `public_repo`, `workflow_id`
