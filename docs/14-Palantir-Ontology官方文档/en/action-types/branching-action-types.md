# Branching action types

Ontology actions integrate with Global Branching, enabling you to test action types on a branch without affecting your production environment. You can run actions, validate their configurations, and observe edits in an isolated branch context before merging changes to `main`. Edits from the branch will not be merged.

For general information on Global Branching concepts and workflows, refer to the [Global Branching documentation](/docs/foundry/global-branching/overview/).

## Running actions on a branch

You can test actions in a Workshop module on a branch to validate that they have been configured correctly. When all relevant object types are indexed on a branch, you can run the action type and see the resulting edits on the branch.

### Prerequisites

To run an action on a branch, all object and link types that are edited by the action type must be indexed on that branch. You can index them through the individual object or link type page, or through the action type page in Ontology Manager.

When you open an action type in Ontology Manager on a branch, a banner appears if it modifies object types or link types that are not indexed on the branch.


For more information, see [Indexing resources modified by an action type](/docs/foundry/ontologies/indexing-on-branch/#indexing-resources-modified-by-an-action-type).

If you run the action before these resources are indexed, the action does not apply its edits. A toast notification explains that the action is valid, but that at least one of the resources it edits is read-only on the branch. The notification links to Ontology Manager, where you can index the remaining resources before you run the action again.

If the action uploads media, the backing media set must also be available on the branch. For more information, see [Uploading media on a branch](#uploading-media-on-a-branch).

:::callout{theme="warning"}
Running actions on a branch is intended as a testing mechanism. Action edits on a branch will not be merged back into `main`.
:::

### Working with function-backed actions on a branch

Function-backed actions on a branch behave differently depending on whether they are branch-aware. Branch-aware functions can be modified on the branch and read schemas from it, while non-branch-aware functions only read schemas from `main`. Regardless of branch-awareness, all function-backed actions execute only on the branch and do not write changes back to `main`. See supported function types in the [Global Branching documentation](/docs/foundry/global-branching/integrations/).

### Uploading media on a branch

You can run an [action that uploads media](/docs/foundry/action-types/upload-media/) on a global branch after adding the backing media set to the branch. The action uploads the media to the media set on the same global branch, where it remains isolated from `main` and other global branches. For information about adding media sets and reading existing media references on a branch, see [Media sets referenced by object types](/docs/foundry/ontologies/branching-ontology/#media-sets-referenced-by-object-types).

## Managing side effects on branches

:::callout{theme="neutral"}
The following information applies specifically to webhooks, functions with external calls, and notifications that are applied **via actions** on branches. Side effects applied through other means will behave as defined by those consumers.
:::

### Webhooks

By default, webhooks do not execute when an action is applied on a branch. This behavior is to prevent accidentally writing to external systems while in a testing environment.

In such cases, you will see a toast notification indicating this behavior.


However, there are some cases where testing a webhook on a branch is desirable, for instance when hitting a READ endpoint.

To override the default behavior, configure the action type's **Security and submission criteria** tab in Ontology Manager to enable webhook executions on branches.


:::callout{theme="warning"}
If webhooks on branches are enabled, the webhook will run exactly as it would on `main`. Consequently, if the webhook is configured to hit an external production environment, it will continue to do that even if the action is executed on a branch.
:::

### Functions with external calls

By default, function-backed action logic with external calls does not execute when an action is applied on a branch; the action fails entirely. This behavior is to prevent accidentally writing to external systems while in a testing environment.

In such cases, you will see a toast notification indicating failure, with an explanation of the behavior.


However, testing on branches is sometimes necessary, for example, when calling READ endpoints. You can override this restriction by enabling functions with external calls on branches in the action type's **Security and submission criteria** tab in Ontology Manager.


:::callout{theme="warning"}
If functions with external calls on branches are enabled, the function will make the same external calls as it would on `main`. Consequently, if the function is configured to hit an external production environment, it will continue to do that even if the action is executed on a branch.
:::

### Notifications

By default, notifications do not execute when an action is applied on a branch. This behavior is to prevent accidentally notifying recipients while in a testing environment.

In such cases, you will see a toast notification indicating this behavior.


However, there are some cases where testing notifications on a branch is desirable.

To override the default behavior, you can enable notifications on branches in the action type's **Security and submission criteria** tab in Ontology Manager.

Additionally, you can specify the notification recipients when the action runs on a branch:

* **Branch owner:** Send all notifications to the branch owner.
* **Default recipients:** Notify the recipients configured on the original notifications.


## Known limitations

* Action edits on a branch are for testing only and will not be merged back into `main`.
* Webhooks and email notifications are not executed by default when an action is run on a branch.
* Functions that make calls to external systems will fail by default when an action is run on a branch.
