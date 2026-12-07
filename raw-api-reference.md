# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonCodecatalystClient](amazon_codecatalyst/client.py)

## AccessTokens

> Source: [AccessTokens](amazon_codecatalyst/apis/access_tokens.py)

<details>
<summary><code>def create_access_token(*, body: V1AccessTokensRequest | V1AccessTokensRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAccessTokenResponse, CreateAccessTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a personal access token (PAT) for the current user. A personal access token (PAT) is similar to a password. It is associated with your user identity for use across all spaces and projects in Amazon CodeCatalyst. You use PATs to access CodeCatalyst from resources that include integrated development environments (IDEs) and Git-based source repositories. PATs represent you in Amazon CodeCatalyst and you can manage them in your user settings.For more information, see Managing personal access tokens in Amazon CodeCatalyst.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_tokens.with_raw_response.create_access_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAccessTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessTokenErrorBody
```

**Async**

```python
result = await async_client.access_tokens.with_raw_response.create_access_token()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAccessTokenResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccessTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1AccessTokensRequest](amazon_codecatalyst/models/v1_access_tokens_request.py) \| [V1AccessTokensRequestDict](amazon_codecatalyst/models/v1_access_tokens_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[CreateAccessTokenResponse](amazon_codecatalyst/models/create_access_token_response.py), [CreateAccessTokenErrorBody](amazon_codecatalyst/errors/create_access_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAccessTokenResponse](amazon_codecatalyst/models/create_access_token_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAccessTokenErrorBody](amazon_codecatalyst/errors/create_access_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_access_token(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAccessTokenErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified personal access token (PAT). A personal access token can only be deleted by the user who created it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_tokens.with_raw_response.delete_access_token("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessTokenErrorBody
```

**Async**

```python
result = await async_client.access_tokens.with_raw_response.delete_access_token("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccessTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the personal access token to delete. You can find the IDs of all PATs associated with your Amazon Web Services Builder ID in a space by calling ListAccessTokens. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAccessTokenErrorBody](amazon_codecatalyst/errors/delete_access_token_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAccessTokenErrorBody](amazon_codecatalyst/errors/delete_access_token_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_access_tokens(*, body: V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccessTokensResponse, ListAccessTokensErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all personal access tokens (PATs) associated with the user who calls the API. You can only list PATs associated with your Amazon Web Services Builder ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.access_tokens.with_raw_response.list_access_tokens()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccessTokensResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessTokensErrorBody
```

**Async**

```python
result = await async_client.access_tokens.with_raw_response.list_access_tokens()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccessTokensResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccessTokensErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1AccessTokensRequestListAccessTokens](amazon_codecatalyst/models/v1_access_tokens_request_list_access_tokens.py) \| [V1AccessTokensRequestListAccessTokensDict](amazon_codecatalyst/models/v1_access_tokens_request_list_access_tokens.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListAccessTokensResponse](amazon_codecatalyst/models/list_access_tokens_response.py), [ListAccessTokensErrorBody](amazon_codecatalyst/errors/list_access_tokens_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccessTokensResponse](amazon_codecatalyst/models/list_access_tokens_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccessTokensErrorBody](amazon_codecatalyst/errors/list_access_tokens_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Devenvironments

> Source: [Devenvironments](amazon_codecatalyst/apis/devenvironments.py)

<details>
<summary><code>def create_dev_environment(space_name: str, project_name: str, *, body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to quickly work on the code stored in the source repositories of your project. When created in the Amazon CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and 16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devenvironments.with_raw_response.create_dev_environment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDevEnvironmentErrorBody
```

**Async**

```python
result = await async_client.devenvironments.with_raw_response.create_dev_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDevEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py) \| [V1SpacesProjectsDevEnvironmentsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[CreateDevEnvironmentResponse](amazon_codecatalyst/models/create_dev_environment_response.py), [CreateDevEnvironmentErrorBody](amazon_codecatalyst/errors/create_dev_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDevEnvironmentResponse](amazon_codecatalyst/models/create_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDevEnvironmentErrorBody](amazon_codecatalyst/errors/create_dev_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dev_environment(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Dev Environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devenvironments.with_raw_response.delete_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDevEnvironmentErrorBody
```

**Async**

```python
result = await async_client.devenvironments.with_raw_response.delete_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDevEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev Environment IDs, use ListDevEnvironments. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[DeleteDevEnvironmentResponse](amazon_codecatalyst/models/delete_dev_environment_response.py), [DeleteDevEnvironmentErrorBody](amazon_codecatalyst/errors/delete_dev_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDevEnvironmentResponse](amazon_codecatalyst/models/delete_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDevEnvironmentErrorBody](amazon_codecatalyst/errors/delete_dev_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dev_environment(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDevEnvironmentResponse, GetDevEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a Dev Environment for a source repository in a project. Dev Environments are specific to the user who creates them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devenvironments.with_raw_response.get_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevEnvironmentErrorBody
```

**Async**

```python
result = await async_client.devenvironments.with_raw_response.get_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment for which you want to view information. To retrieve a list of Dev Environment IDs, use ListDevEnvironments. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetDevEnvironmentResponse](amazon_codecatalyst/models/get_dev_environment_response.py), [GetDevEnvironmentErrorBody](amazon_codecatalyst/errors/get_dev_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDevEnvironmentResponse](amazon_codecatalyst/models/get_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDevEnvironmentErrorBody](amazon_codecatalyst/errors/get_dev_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dev_environments(space_name: str, *, body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDevEnvironmentsResponse, ListDevEnvironmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of Dev Environments in a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devenvironments.with_raw_response.list_dev_environments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironmentsErrorBody
```

**Async**

```python
result = await async_client.devenvironments.with_raw_response.list_dev_environments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>body</code> | <code>[V1SpacesDevEnvironmentsRequest](amazon_codecatalyst/models/v1_spaces_dev_environments_request.py) \| [V1SpacesDevEnvironmentsRequestDict](amazon_codecatalyst/models/v1_spaces_dev_environments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListDevEnvironmentsResponse](amazon_codecatalyst/models/list_dev_environments_response.py), [ListDevEnvironmentsErrorBody](amazon_codecatalyst/errors/list_dev_environments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDevEnvironmentsResponse](amazon_codecatalyst/models/list_dev_environments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDevEnvironmentsErrorBody](amazon_codecatalyst/errors/list_dev_environments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dev_environment(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a restart.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.devenvironments.with_raw_response.update_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDevEnvironmentErrorBody
```

**Async**

```python
result = await async_client.devenvironments.with_raw_response.update_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDevEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsIdRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py) \| [V1SpacesProjectsDevEnvironmentsIdRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[UpdateDevEnvironmentResponse](amazon_codecatalyst/models/update_dev_environment_response.py), [UpdateDevEnvironmentErrorBody](amazon_codecatalyst/errors/update_dev_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDevEnvironmentResponse](amazon_codecatalyst/models/update_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDevEnvironmentErrorBody](amazon_codecatalyst/errors/update_dev_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_codecatalyst/apis/operations.py)

<details>
<summary><code>def get_workflow(space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_workflow(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_workflow(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>id_</code> | <code>str</code> | The ID of the workflow. To rerieve a list of workflow IDs, use ListWorkflows. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetWorkflowResponse](amazon_codecatalyst/models/get_workflow_response.py), [GetWorkflowErrorBody](amazon_codecatalyst/errors/get_workflow_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowResponse](amazon_codecatalyst/models/get_workflow_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowErrorBody](amazon_codecatalyst/errors/get_workflow_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflows(space_name: str, project_name: str, *, next_token: str | None = None, max_results: int | None = None, body: V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of workflows in a specified project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_workflows("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_workflows("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>next_token</code> | <code>str \| None</code> | A token returned from a call to this API to indicate the next batch of results to return, if any.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a NextToken element, which you can use to obtain additional results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1SpacesProjectsWorkflowsRequest](amazon_codecatalyst/models/v1_spaces_projects_workflows_request.py) \| [V1SpacesProjectsWorkflowsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_workflows_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListWorkflowsResponse](amazon_codecatalyst/models/list_workflows_response.py), [ListWorkflowsErrorBody](amazon_codecatalyst/errors/list_workflows_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowsResponse](amazon_codecatalyst/models/list_workflows_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowsErrorBody](amazon_codecatalyst/errors/list_workflows_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Session

> Source: [Session](amazon_codecatalyst/apis/session.py)

<details>
<summary><code>def list_dev_environment_sessions(space_name: str, project_name: str, dev_environment_id: str, *, body: V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of active sessions for a Dev Environment in a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.list_dev_environment_sessions(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironmentSessionsErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.list_dev_environment_sessions(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironmentSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>dev_environment_id</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py) \| [V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListDevEnvironmentSessionsResponse](amazon_codecatalyst/models/list_dev_environment_sessions_response.py), [ListDevEnvironmentSessionsErrorBody](amazon_codecatalyst/errors/list_dev_environment_sessions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDevEnvironmentSessionsResponse](amazon_codecatalyst/models/list_dev_environment_sessions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDevEnvironmentSessionsErrorBody](amazon_codecatalyst/errors/list_dev_environment_sessions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_dev_environment_session(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a session for a specified Dev Environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.start_dev_environment_session(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDevEnvironmentSessionErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.start_dev_environment_session(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDevEnvironmentSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsIdSessionRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py) \| [V1SpacesProjectsDevEnvironmentsIdSessionRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StartDevEnvironmentSessionResponse](amazon_codecatalyst/models/start_dev_environment_session_response.py), [StartDevEnvironmentSessionErrorBody](amazon_codecatalyst/errors/start_dev_environment_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDevEnvironmentSessionResponse](amazon_codecatalyst/models/start_dev_environment_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDevEnvironmentSessionErrorBody](amazon_codecatalyst/errors/start_dev_environment_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_dev_environment_session(space_name: str, project_name: str, id_: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a session for a specified Dev Environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.stop_dev_environment_session(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDevEnvironmentSessionErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.stop_dev_environment_session(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDevEnvironmentSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments. |
| <code>session_id</code> | <code>str</code> | The system-generated unique ID of the Dev Environment session. This ID is returned by StartDevEnvironmentSession. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StopDevEnvironmentSessionResponse](amazon_codecatalyst/models/stop_dev_environment_session_response.py), [StopDevEnvironmentSessionErrorBody](amazon_codecatalyst/errors/stop_dev_environment_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopDevEnvironmentSessionResponse](amazon_codecatalyst/models/stop_dev_environment_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopDevEnvironmentSessionErrorBody](amazon_codecatalyst/errors/stop_dev_environment_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def verify_session(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[VerifySessionResponse, VerifySessionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Verifies whether the calling user has a valid Amazon CodeCatalyst login and session. If successful, this returns the ID of the user in Amazon CodeCatalyst.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.session.with_raw_response.verify_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifySessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifySessionErrorBody
```

**Async**

```python
result = await async_client.session.with_raw_response.verify_session()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type VerifySessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type VerifySessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[VerifySessionResponse](amazon_codecatalyst/models/verify_session_response.py), [VerifySessionErrorBody](amazon_codecatalyst/errors/verify_session_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[VerifySessionResponse](amazon_codecatalyst/models/verify_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[VerifySessionErrorBody](amazon_codecatalyst/errors/verify_session_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Spaces

> Source: [Spaces](amazon_codecatalyst/apis/spaces.py)

<details>
<summary><code>def create_dev_environment2(space_name: str, project_name: str, *, body: V1SpacesProjectsDevEnvironmentsRequest | V1SpacesProjectsDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDevEnvironmentResponse, CreateDevEnvironment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Dev Environment in Amazon CodeCatalyst, a cloud-based development environment that you can use to quickly work on the code stored in the source repositories of your project. When created in the Amazon CodeCatalyst console, by default a Dev Environment is configured to have a 2 core processor, 4GB of RAM, and 16GB of persistent storage. None of these defaults apply to a Dev Environment created programmatically.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.create_dev_environment2("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDevEnvironment2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.create_dev_environment2(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDevEnvironment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py) \| [V1SpacesProjectsDevEnvironmentsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[CreateDevEnvironmentResponse](amazon_codecatalyst/models/create_dev_environment_response.py), [CreateDevEnvironment2ErrorBody](amazon_codecatalyst/errors/create_dev_environment2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDevEnvironmentResponse](amazon_codecatalyst/models/create_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDevEnvironment2ErrorBody](amazon_codecatalyst/errors/create_dev_environment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_project(space_name: str, *, body: V1SpacesProjectsRequest | V1SpacesProjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProjectResponse, CreateProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a project in a specified space.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.create_project("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.create_project("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>body</code> | <code>[V1SpacesProjectsRequest](amazon_codecatalyst/models/v1_spaces_projects_request.py) \| [V1SpacesProjectsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[CreateProjectResponse](amazon_codecatalyst/models/create_project_response.py), [CreateProjectErrorBody](amazon_codecatalyst/errors/create_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProjectResponse](amazon_codecatalyst/models/create_project_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProjectErrorBody](amazon_codecatalyst/errors/create_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_source_repository(space_name: str, project_name: str, name: str, *, body: V1SpacesProjectsSourceRepositoriesNameRequest | V1SpacesProjectsSourceRepositoriesNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSourceRepositoryResponse, CreateSourceRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an empty Git-based source repository in a specified project. The repository is created with an initial empty commit with a default branch named main.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.create_source_repository(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSourceRepositoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSourceRepositoryErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.create_source_repository(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSourceRepositoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSourceRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>name</code> | <code>str</code> | The name of the source repository. For more information about name requirements, see Quotas for source repositories. |
| <code>body</code> | <code>[V1SpacesProjectsSourceRepositoriesNameRequest](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_name_request.py) \| [V1SpacesProjectsSourceRepositoriesNameRequestDict](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_name_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[CreateSourceRepositoryResponse](amazon_codecatalyst/models/create_source_repository_response.py), [CreateSourceRepositoryErrorBody](amazon_codecatalyst/errors/create_source_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSourceRepositoryResponse](amazon_codecatalyst/models/create_source_repository_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSourceRepositoryErrorBody](amazon_codecatalyst/errors/create_source_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_source_repository_branch(space_name: str, project_name: str, source_repository_name: str, name: str, *, body: V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSourceRepositoryBranchResponse, CreateSourceRepositoryBranchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a branch in a specified source repository in Amazon CodeCatalyst. This API only creates a branch in a source repository hosted in Amazon CodeCatalyst. You cannot use this API to create a branch in a linked repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.create_source_repository_branch(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSourceRepositoryBranchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSourceRepositoryBranchErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.create_source_repository_branch(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSourceRepositoryBranchResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSourceRepositoryBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>source_repository_name</code> | <code>str</code> | The name of the repository where you want to create a branch. |
| <code>name</code> | <code>str</code> | The name for the branch you're creating. |
| <code>body</code> | <code>[V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequest](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_name_request.py) \| [V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesNameRequestDict](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_name_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[CreateSourceRepositoryBranchResponse](amazon_codecatalyst/models/create_source_repository_branch_response.py), [CreateSourceRepositoryBranchErrorBody](amazon_codecatalyst/errors/create_source_repository_branch_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSourceRepositoryBranchResponse](amazon_codecatalyst/models/create_source_repository_branch_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSourceRepositoryBranchErrorBody](amazon_codecatalyst/errors/create_source_repository_branch_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_dev_environment2(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDevEnvironmentResponse, DeleteDevEnvironment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Dev Environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.delete_dev_environment2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDevEnvironment2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.delete_dev_environment2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDevEnvironment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment you want to delete. To retrieve a list of Dev Environment IDs, use ListDevEnvironments. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[DeleteDevEnvironmentResponse](amazon_codecatalyst/models/delete_dev_environment_response.py), [DeleteDevEnvironment2ErrorBody](amazon_codecatalyst/errors/delete_dev_environment2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDevEnvironmentResponse](amazon_codecatalyst/models/delete_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDevEnvironment2ErrorBody](amazon_codecatalyst/errors/delete_dev_environment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project(space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteProjectResponse, DeleteProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a project in a space.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.delete_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.delete_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>name</code> | <code>str</code> | The name of the project in the space. To retrieve a list of project names, use ListProjects. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[DeleteProjectResponse](amazon_codecatalyst/models/delete_project_response.py), [DeleteProjectErrorBody](amazon_codecatalyst/errors/delete_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteProjectResponse](amazon_codecatalyst/models/delete_project_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProjectErrorBody](amazon_codecatalyst/errors/delete_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_source_repository(space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteSourceRepositoryResponse, DeleteSourceRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a source repository in Amazon CodeCatalyst. You cannot use this API to delete a linked repository. It can only be used to delete a Amazon CodeCatalyst source repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.delete_source_repository(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSourceRepositoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSourceRepositoryErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.delete_source_repository(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSourceRepositoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSourceRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>name</code> | <code>str</code> | The name of the source repository. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[DeleteSourceRepositoryResponse](amazon_codecatalyst/models/delete_source_repository_response.py), [DeleteSourceRepositoryErrorBody](amazon_codecatalyst/errors/delete_source_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteSourceRepositoryResponse](amazon_codecatalyst/models/delete_source_repository_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSourceRepositoryErrorBody](amazon_codecatalyst/errors/delete_source_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_space(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteSpaceResponse, DeleteSpaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a space. Deleting a space cannot be undone. Additionally, since space names must be unique across Amazon CodeCatalyst, you cannot reuse names of deleted spaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.delete_space("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSpaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSpaceErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.delete_space("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSpaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSpaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the space. To retrieve a list of space names, use ListSpaces. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[DeleteSpaceResponse](amazon_codecatalyst/models/delete_space_response.py), [DeleteSpaceErrorBody](amazon_codecatalyst/errors/delete_space_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteSpaceResponse](amazon_codecatalyst/models/delete_space_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSpaceErrorBody](amazon_codecatalyst/errors/delete_space_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dev_environment2(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDevEnvironmentResponse, GetDevEnvironment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a Dev Environment for a source repository in a project. Dev Environments are specific to the user who creates them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.get_dev_environment2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevEnvironment2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.get_dev_environment2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDevEnvironment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment for which you want to view information. To retrieve a list of Dev Environment IDs, use ListDevEnvironments. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetDevEnvironmentResponse](amazon_codecatalyst/models/get_dev_environment_response.py), [GetDevEnvironment2ErrorBody](amazon_codecatalyst/errors/get_dev_environment2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDevEnvironmentResponse](amazon_codecatalyst/models/get_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDevEnvironment2ErrorBody](amazon_codecatalyst/errors/get_dev_environment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_project(space_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProjectResponse, GetProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.get_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.get_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>name</code> | <code>str</code> | The name of the project in the space. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetProjectResponse](amazon_codecatalyst/models/get_project_response.py), [GetProjectErrorBody](amazon_codecatalyst/errors/get_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProjectResponse](amazon_codecatalyst/models/get_project_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProjectErrorBody](amazon_codecatalyst/errors/get_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_source_repository(space_name: str, project_name: str, name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSourceRepositoryResponse, GetSourceRepositoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a source repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.get_source_repository(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSourceRepositoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSourceRepositoryErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.get_source_repository(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSourceRepositoryResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSourceRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>name</code> | <code>str</code> | The name of the source repository. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetSourceRepositoryResponse](amazon_codecatalyst/models/get_source_repository_response.py), [GetSourceRepositoryErrorBody](amazon_codecatalyst/errors/get_source_repository_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSourceRepositoryResponse](amazon_codecatalyst/models/get_source_repository_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSourceRepositoryErrorBody](amazon_codecatalyst/errors/get_source_repository_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_source_repository_clone_urls(space_name: str, project_name: str, source_repository_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSourceRepositoryCloneUrlsResponse, GetSourceRepositoryCloneUrlsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the URLs that can be used with a Git client to clone a source repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.get_source_repository_clone_urls(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSourceRepositoryCloneUrlsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSourceRepositoryCloneUrlsErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.get_source_repository_clone_urls(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSourceRepositoryCloneUrlsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSourceRepositoryCloneUrlsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>source_repository_name</code> | <code>str</code> | The name of the source repository. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetSourceRepositoryCloneUrlsResponse](amazon_codecatalyst/models/get_source_repository_clone_urls_response.py), [GetSourceRepositoryCloneUrlsErrorBody](amazon_codecatalyst/errors/get_source_repository_clone_urls_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSourceRepositoryCloneUrlsResponse](amazon_codecatalyst/models/get_source_repository_clone_urls_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSourceRepositoryCloneUrlsErrorBody](amazon_codecatalyst/errors/get_source_repository_clone_urls_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_space(name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSpaceResponse, GetSpaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about an space.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.get_space("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSpaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSpaceErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.get_space("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSpaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSpaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the space. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetSpaceResponse](amazon_codecatalyst/models/get_space_response.py), [GetSpaceErrorBody](amazon_codecatalyst/errors/get_space_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSpaceResponse](amazon_codecatalyst/models/get_space_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSpaceErrorBody](amazon_codecatalyst/errors/get_space_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription(space_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionResponse, GetSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the Amazon Web Services account used for billing purposes and the billing plan for the space.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.get_subscription("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.get_subscription("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetSubscriptionResponse](amazon_codecatalyst/models/get_subscription_response.py), [GetSubscriptionErrorBody](amazon_codecatalyst/errors/get_subscription_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionResponse](amazon_codecatalyst/models/get_subscription_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionErrorBody](amazon_codecatalyst/errors/get_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dev_environment_sessions2(space_name: str, project_name: str, dev_environment_id: str, *, body: V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest | V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDevEnvironmentSessionsResponse, ListDevEnvironmentSessions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of active sessions for a Dev Environment in a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_dev_environment_sessions2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironmentSessions2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_dev_environment_sessions2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentSessionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironmentSessions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>dev_environment_id</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py) \| [V1SpacesProjectsDevEnvironmentsDevEnvironmentIdSessionsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_dev_environment_id_sessions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListDevEnvironmentSessionsResponse](amazon_codecatalyst/models/list_dev_environment_sessions_response.py), [ListDevEnvironmentSessions2ErrorBody](amazon_codecatalyst/errors/list_dev_environment_sessions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDevEnvironmentSessionsResponse](amazon_codecatalyst/models/list_dev_environment_sessions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDevEnvironmentSessions2ErrorBody](amazon_codecatalyst/errors/list_dev_environment_sessions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_dev_environments2(space_name: str, *, body: V1SpacesDevEnvironmentsRequest | V1SpacesDevEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDevEnvironmentsResponse, ListDevEnvironments2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of Dev Environments in a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_dev_environments2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironments2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_dev_environments2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDevEnvironmentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDevEnvironments2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>body</code> | <code>[V1SpacesDevEnvironmentsRequest](amazon_codecatalyst/models/v1_spaces_dev_environments_request.py) \| [V1SpacesDevEnvironmentsRequestDict](amazon_codecatalyst/models/v1_spaces_dev_environments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListDevEnvironmentsResponse](amazon_codecatalyst/models/list_dev_environments_response.py), [ListDevEnvironments2ErrorBody](amazon_codecatalyst/errors/list_dev_environments2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDevEnvironmentsResponse](amazon_codecatalyst/models/list_dev_environments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDevEnvironments2ErrorBody](amazon_codecatalyst/errors/list_dev_environments2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_event_logs(space_name: str, *, body: V1SpacesEventLogsRequest | V1SpacesEventLogsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEventLogsResponse, ListEventLogsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of events that occurred during a specific time in a space. You can use these events to audit user and system activity in a space. For more information, see Monitoring in the Amazon CodeCatalyst User Guide. ListEventLogs guarantees events for the last 30 days in a given space. You can also view and retrieve a list of management events over the last 90 days for Amazon CodeCatalyst in the CloudTrail console by viewing Event history, or by creating a trail to create and maintain a record of events that extends past 90 days. For more information, see Working with CloudTrail Event History and Working with CloudTrail trails.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_event_logs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEventLogsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventLogsErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_event_logs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEventLogsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEventLogsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>body</code> | <code>[V1SpacesEventLogsRequest](amazon_codecatalyst/models/v1_spaces_event_logs_request.py) \| [V1SpacesEventLogsRequestDict](amazon_codecatalyst/models/v1_spaces_event_logs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListEventLogsResponse](amazon_codecatalyst/models/list_event_logs_response.py), [ListEventLogsErrorBody](amazon_codecatalyst/errors/list_event_logs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEventLogsResponse](amazon_codecatalyst/models/list_event_logs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEventLogsErrorBody](amazon_codecatalyst/errors/list_event_logs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_projects(space_name: str, *, body: V1SpacesProjectsRequestListProjects | V1SpacesProjectsRequestListProjectsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProjectsResponse, ListProjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of projects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_projects("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectsErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_projects("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>body</code> | <code>[V1SpacesProjectsRequestListProjects](amazon_codecatalyst/models/v1_spaces_projects_request_list_projects.py) \| [V1SpacesProjectsRequestListProjectsDict](amazon_codecatalyst/models/v1_spaces_projects_request_list_projects.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListProjectsResponse](amazon_codecatalyst/models/list_projects_response.py), [ListProjectsErrorBody](amazon_codecatalyst/errors/list_projects_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProjectsResponse](amazon_codecatalyst/models/list_projects_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProjectsErrorBody](amazon_codecatalyst/errors/list_projects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_source_repositories(space_name: str, project_name: str, *, body: V1SpacesProjectsSourceRepositoriesRequest | V1SpacesProjectsSourceRepositoriesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSourceRepositoriesResponse, ListSourceRepositoriesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of source repositories in a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_source_repositories("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSourceRepositoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourceRepositoriesErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_source_repositories(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSourceRepositoriesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourceRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>body</code> | <code>[V1SpacesProjectsSourceRepositoriesRequest](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_request.py) \| [V1SpacesProjectsSourceRepositoriesRequestDict](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListSourceRepositoriesResponse](amazon_codecatalyst/models/list_source_repositories_response.py), [ListSourceRepositoriesErrorBody](amazon_codecatalyst/errors/list_source_repositories_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSourceRepositoriesResponse](amazon_codecatalyst/models/list_source_repositories_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSourceRepositoriesErrorBody](amazon_codecatalyst/errors/list_source_repositories_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_source_repository_branches(space_name: str, project_name: str, source_repository_name: str, *, body: V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest | V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSourceRepositoryBranchesResponse, ListSourceRepositoryBranchesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of branches in a specified source repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_source_repository_branches(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSourceRepositoryBranchesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourceRepositoryBranchesErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_source_repository_branches(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSourceRepositoryBranchesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSourceRepositoryBranchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>source_repository_name</code> | <code>str</code> | The name of the source repository. |
| <code>body</code> | <code>[V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequest](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_request.py) \| [V1SpacesProjectsSourceRepositoriesSourceRepositoryNameBranchesRequestDict](amazon_codecatalyst/models/v1_spaces_projects_source_repositories_source_repository_name_branches_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListSourceRepositoryBranchesResponse](amazon_codecatalyst/models/list_source_repository_branches_response.py), [ListSourceRepositoryBranchesErrorBody](amazon_codecatalyst/errors/list_source_repository_branches_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSourceRepositoryBranchesResponse](amazon_codecatalyst/models/list_source_repository_branches_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSourceRepositoryBranchesErrorBody](amazon_codecatalyst/errors/list_source_repository_branches_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_spaces(*, body: V1SpacesRequestListSpaces | V1SpacesRequestListSpacesDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSpacesResponse, ListSpacesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of spaces.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.list_spaces()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSpacesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSpacesErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.list_spaces()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSpacesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSpacesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V1SpacesRequestListSpaces](amazon_codecatalyst/models/v1_spaces_request_list_spaces.py) \| [V1SpacesRequestListSpacesDict](amazon_codecatalyst/models/v1_spaces_request_list_spaces.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListSpacesResponse](amazon_codecatalyst/models/list_spaces_response.py), [ListSpacesErrorBody](amazon_codecatalyst/errors/list_spaces_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSpacesResponse](amazon_codecatalyst/models/list_spaces_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSpacesErrorBody](amazon_codecatalyst/errors/list_spaces_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_dev_environment(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdStartRequest | V1SpacesProjectsDevEnvironmentsIdStartRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDevEnvironmentResponse, StartDevEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a specified Dev Environment and puts it into an active state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.start_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDevEnvironmentErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.start_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDevEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsIdStartRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_start_request.py) \| [V1SpacesProjectsDevEnvironmentsIdStartRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_start_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StartDevEnvironmentResponse](amazon_codecatalyst/models/start_dev_environment_response.py), [StartDevEnvironmentErrorBody](amazon_codecatalyst/errors/start_dev_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDevEnvironmentResponse](amazon_codecatalyst/models/start_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDevEnvironmentErrorBody](amazon_codecatalyst/errors/start_dev_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_dev_environment_session2(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdSessionRequest | V1SpacesProjectsDevEnvironmentsIdSessionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDevEnvironmentSessionResponse, StartDevEnvironmentSession2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a session for a specified Dev Environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.start_dev_environment_session2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDevEnvironmentSession2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.start_dev_environment_session2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDevEnvironmentSession2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsIdSessionRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py) \| [V1SpacesProjectsDevEnvironmentsIdSessionRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_session_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StartDevEnvironmentSessionResponse](amazon_codecatalyst/models/start_dev_environment_session_response.py), [StartDevEnvironmentSession2ErrorBody](amazon_codecatalyst/errors/start_dev_environment_session2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDevEnvironmentSessionResponse](amazon_codecatalyst/models/start_dev_environment_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDevEnvironmentSession2ErrorBody](amazon_codecatalyst/errors/start_dev_environment_session2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_dev_environment(space_name: str, project_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopDevEnvironmentResponse, StopDevEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Pauses a specified Dev Environment and places it in a non-running state. Stopped Dev Environments do not consume compute minutes.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.stop_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDevEnvironmentErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.stop_dev_environment(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDevEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StopDevEnvironmentResponse](amazon_codecatalyst/models/stop_dev_environment_response.py), [StopDevEnvironmentErrorBody](amazon_codecatalyst/errors/stop_dev_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopDevEnvironmentResponse](amazon_codecatalyst/models/stop_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopDevEnvironmentErrorBody](amazon_codecatalyst/errors/stop_dev_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_dev_environment_session2(space_name: str, project_name: str, id_: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopDevEnvironmentSessionResponse, StopDevEnvironmentSession2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a session for a specified Dev Environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.stop_dev_environment_session2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDevEnvironmentSession2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.stop_dev_environment_session2(
    "some example string", "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopDevEnvironmentSessionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopDevEnvironmentSession2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. To obtain this ID, use ListDevEnvironments. |
| <code>session_id</code> | <code>str</code> | The system-generated unique ID of the Dev Environment session. This ID is returned by StartDevEnvironmentSession. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StopDevEnvironmentSessionResponse](amazon_codecatalyst/models/stop_dev_environment_session_response.py), [StopDevEnvironmentSession2ErrorBody](amazon_codecatalyst/errors/stop_dev_environment_session2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopDevEnvironmentSessionResponse](amazon_codecatalyst/models/stop_dev_environment_session_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopDevEnvironmentSession2ErrorBody](amazon_codecatalyst/errors/stop_dev_environment_session2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_dev_environment2(space_name: str, project_name: str, id_: str, *, body: V1SpacesProjectsDevEnvironmentsIdRequest | V1SpacesProjectsDevEnvironmentsIdRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDevEnvironmentResponse, UpdateDevEnvironment2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes one or more values for a Dev Environment. Updating certain values of the Dev Environment will cause a restart.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.update_dev_environment2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDevEnvironment2ErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.update_dev_environment2(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDevEnvironmentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDevEnvironment2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>id_</code> | <code>str</code> | The system-generated unique ID of the Dev Environment. |
| <code>body</code> | <code>[V1SpacesProjectsDevEnvironmentsIdRequest](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py) \| [V1SpacesProjectsDevEnvironmentsIdRequestDict](amazon_codecatalyst/models/v1_spaces_projects_dev_environments_id_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[UpdateDevEnvironmentResponse](amazon_codecatalyst/models/update_dev_environment_response.py), [UpdateDevEnvironment2ErrorBody](amazon_codecatalyst/errors/update_dev_environment2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDevEnvironmentResponse](amazon_codecatalyst/models/update_dev_environment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDevEnvironment2ErrorBody](amazon_codecatalyst/errors/update_dev_environment2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_project(space_name: str, name: str, *, body: V1SpacesProjectsRequestUpdateProject | V1SpacesProjectsRequestUpdateProjectDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProjectResponse, UpdateProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes one or more values for a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.update_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.update_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProjectResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>name</code> | <code>str</code> | The name of the project. |
| <code>body</code> | <code>[V1SpacesProjectsRequestUpdateProject](amazon_codecatalyst/models/v1_spaces_projects_request_update_project.py) \| [V1SpacesProjectsRequestUpdateProjectDict](amazon_codecatalyst/models/v1_spaces_projects_request_update_project.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[UpdateProjectResponse](amazon_codecatalyst/models/update_project_response.py), [UpdateProjectErrorBody](amazon_codecatalyst/errors/update_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProjectResponse](amazon_codecatalyst/models/update_project_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProjectErrorBody](amazon_codecatalyst/errors/update_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_space(name: str, *, body: V1SpacesRequest | V1SpacesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSpaceResponse, UpdateSpaceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Changes one or more values for a space.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.spaces.with_raw_response.update_space("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSpaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSpaceErrorBody
```

**Async**

```python
result = await async_client.spaces.with_raw_response.update_space("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSpaceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSpaceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>name</code> | <code>str</code> | The name of the space. |
| <code>body</code> | <code>[V1SpacesRequest](amazon_codecatalyst/models/v1_spaces_request.py) \| [V1SpacesRequestDict](amazon_codecatalyst/models/v1_spaces_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[UpdateSpaceResponse](amazon_codecatalyst/models/update_space_response.py), [UpdateSpaceErrorBody](amazon_codecatalyst/errors/update_space_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSpaceResponse](amazon_codecatalyst/models/update_space_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSpaceErrorBody](amazon_codecatalyst/errors/update_space_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserDetails

> Source: [UserDetails](amazon_codecatalyst/apis/user_details.py)

<details>
<summary><code>def get_user_details(*, id_: str | None = None, user_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUserDetailsResponse, GetUserDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_details.with_raw_response.get_user_details()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUserDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserDetailsErrorBody
```

**Async**

```python
result = await async_client.user_details.with_raw_response.get_user_details()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUserDetailsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str \| None</code> | The system-generated unique ID of the user.<br>**Default**: <code>None</code> |
| <code>user_name</code> | <code>str \| None</code> | The name of the user as displayed in Amazon CodeCatalyst.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetUserDetailsResponse](amazon_codecatalyst/models/get_user_details_response.py), [GetUserDetailsErrorBody](amazon_codecatalyst/errors/get_user_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUserDetailsResponse](amazon_codecatalyst/models/get_user_details_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUserDetailsErrorBody](amazon_codecatalyst/errors/get_user_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Workflowruns

> Source: [Workflowruns](amazon_codecatalyst/apis/workflowruns.py)

<details>
<summary><code>def get_workflow_run(space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetWorkflowRunResponse, GetWorkflowRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specified run of a workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflowruns.with_raw_response.get_workflow_run(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowRunErrorBody
```

**Async**

```python
result = await async_client.workflowruns.with_raw_response.get_workflow_run(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetWorkflowRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetWorkflowRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>id_</code> | <code>str</code> | The ID of the workflow run. To retrieve a list of workflow run IDs, use ListWorkflowRuns. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[GetWorkflowRunResponse](amazon_codecatalyst/models/get_workflow_run_response.py), [GetWorkflowRunErrorBody](amazon_codecatalyst/errors/get_workflow_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetWorkflowRunResponse](amazon_codecatalyst/models/get_workflow_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetWorkflowRunErrorBody](amazon_codecatalyst/errors/get_workflow_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_workflow_runs(space_name: str, project_name: str, *, workflow_id: str | None = None, next_token: str | None = None, max_results: int | None = None, body: V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns | V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListWorkflowRunsResponse, ListWorkflowRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of workflow runs of a specified workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflowruns.with_raw_response.list_workflow_runs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowRunsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowRunsErrorBody
```

**Async**

```python
result = await async_client.workflowruns.with_raw_response.list_workflow_runs(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListWorkflowRunsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListWorkflowRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>workflow_id</code> | <code>str \| None</code> | The ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | A token returned from a call to this API to indicate the next batch of results to return, if any.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to show in a single call to this API. If the number of results is larger than the number you specified, the response will include a NextToken element, which you can use to obtain additional results.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V1SpacesProjectsWorkflowRunsRequestListWorkflowRuns](amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request_list_workflow_runs.py) \| [V1SpacesProjectsWorkflowRunsRequestListWorkflowRunsDict](amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request_list_workflow_runs.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[ListWorkflowRunsResponse](amazon_codecatalyst/models/list_workflow_runs_response.py), [ListWorkflowRunsErrorBody](amazon_codecatalyst/errors/list_workflow_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListWorkflowRunsResponse](amazon_codecatalyst/models/list_workflow_runs_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListWorkflowRunsErrorBody](amazon_codecatalyst/errors/list_workflow_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_workflow_run(space_name: str, project_name: str, workflow_id: str, *, body: V1SpacesProjectsWorkflowRunsRequest | V1SpacesProjectsWorkflowRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartWorkflowRunResponse, StartWorkflowRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Begins a run of a specified workflow.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.workflowruns.with_raw_response.start_workflow_run(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartWorkflowRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartWorkflowRunErrorBody
```

**Async**

```python
result = await async_client.workflowruns.with_raw_response.start_workflow_run(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartWorkflowRunResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartWorkflowRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>space_name</code> | <code>str</code> | The name of the space. |
| <code>project_name</code> | <code>str</code> | The name of the project in the space. |
| <code>workflow_id</code> | <code>str</code> | The system-generated unique ID of the workflow. To retrieve a list of workflow IDs, use ListWorkflows. |
| <code>body</code> | <code>[V1SpacesProjectsWorkflowRunsRequest](amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request.py) \| [V1SpacesProjectsWorkflowRunsRequestDict](amazon_codecatalyst/models/v1_spaces_projects_workflow_runs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecatalyst/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_codecatalyst/core/results.py)&#91;[StartWorkflowRunResponse](amazon_codecatalyst/models/start_workflow_run_response.py), [StartWorkflowRunErrorBody](amazon_codecatalyst/errors/start_workflow_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartWorkflowRunResponse](amazon_codecatalyst/models/start_workflow_run_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartWorkflowRunErrorBody](amazon_codecatalyst/errors/start_workflow_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_codecatalyst/models/validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_codecatalyst/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_codecatalyst/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_codecatalyst/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_codecatalyst/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_codecatalyst/models/throttling_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecatalyst/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

