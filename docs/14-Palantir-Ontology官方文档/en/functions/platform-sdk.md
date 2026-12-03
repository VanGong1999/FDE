# Use platform APIs with the Foundry platform SDK

Foundry APIs expose a variety of functionality that you can leverage with the [Foundry platform SDK](/docs/foundry/api/v2/general/overview/sdks/#foundry-platform-software-development-kits) library through functions. You can use the platform SDK to build functions for administrative or governance workflows, interact with schedules and builds, access media sets, and more.

:::callout{theme="warning"}
First-class authentication is not supported for TypeScript v1 functions. We recommend using Python functions and TypeScript v2 functions for these workflows.
:::

## Install the SDK

To install the Foundry platform SDK, navigate to the **Libraries** side panel in your code repository and search for the SDK name: `foundry-platform-sdk` for Python, or `@osdk/foundry` for TypeScript.



### Python version compatibility

The Python `foundry-platform-sdk` requires Python 3.9 or later. Support for Python 3.14 begins with `foundry-platform-sdk` version 1.93.0. Earlier SDK versions can return `typing` module errors with Python 3.14. To resolve these errors, upgrade to version 1.93.0 or later. Alternatively, use Python 3.11, 3.12, or 3.13.

## Initialize your client

Your function requires authentication to interact with Foundry APIs. This process involves instantiating an authenticated “client” through which you can make requests to the Foundry APIs through the SDK. In TypeScript v2 repositories, this requires the `@osdk/client` library, which should be pre-installed. You can verify this by looking for the green pin:


## Use platform APIs

Once your function is authenticated, you can start using Foundry APIs. The examples below show how to call a language model or query media sets in both Python and TypeScript:

```typescript tab="TypeScript v2"
import {
    Client, // Use Client if your function interacts with the Ontology
    PlatformClient // Use PlatformClient if your function does not interact with the Ontology
} from "@osdk/client";
import { Functions } from "@osdk/foundry";

export default async function useLlm(
    client: PlatformClient, // This parameter gets populated by Foundry at runtime
    prompt: string
): Promise<string> {

    const promptMessage = [
        {
            role: "USER",
            content: prompt
        }
    ];
    const result = await Functions.Queries.execute(
        client,
        "com.foundry.languagemodelservice.models.gpt41.CreateChatCompletion",
        {
            parameters: {
                messages: promptMessage
            }
        },
        {
            preview: true, // Required only for unstable endpoints, see API reference
        }
    );
    return result.value["completion"] as string;
}
```

```python tab="Python"
from foundry_sdk import FoundryClient

@function
def media_item_to_base64(media_item_rid: str, media_set_rid: str) -> str:
    foundry_client = FoundryClient()

    result = foundry_client.media_sets.MediaSet.read(
        media_set_rid=media_set_rid,
        media_item_rid=media_item_rid,
        preview=True  # Required only for unstable endpoints, see API reference
    )

    # Convert the binary stream to a base64 encoded string
    base64_encoded = base64.b64encode(result).decode('utf-8')

    return base64_encoded
```

### Client permissions

For functions that do not use scoped mode, the TypeScript v2 and Python clients have the following permissions scope:

* `api:admin-read`
* `api:functions-read`
* `api:ontologies-read`
* `api:orchestration-read`
* `api:usage:mediasets-read`
* `api:usage:ontologies-write`

Each platform API endpoint requires certain scopes to hit the endpoint. Documentation on these scopes can be found in the [API reference](/docs/foundry/api/v2).

:::callout{theme="warning"}
The default function token does not support direct dataset reads. To read datasets from a serverless function, enable [scoped mode](/docs/foundry/functions/scoped-mode/) and declare the required datasets and authorizations. Scoped mode does not support [deployed functions](/docs/foundry/functions/functions-deployed/). Code that succeeds in Code Workspaces live preview can still fail after you publish it, because published functions run with different permissions.
:::

For scoped functions, the declared scope determines resource access and supported operations. The caller must still have the required permissions. See [Scoped mode](/docs/foundry/functions/scoped-mode/) for setup, examples, and troubleshooting.
