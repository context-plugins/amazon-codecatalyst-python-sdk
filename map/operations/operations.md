<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_codecatalyst/apis/operations.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_workflow

- **Route**: `GET /v1/spaces/{spaceName}/projects/{projectName}/workflows/{id}`
- **Auth**: `sigv4`
- **Signature**: `def get_workflow(space_name: str, id_: str, project_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `id_`, `project_name`
- **Params**: `space_name` — path `spaceName` · `id_` — path `id` · `project_name` — path `projectName`
- **Returns (parsed)**: `GetWorkflowResponse`
- **Returns (raw)**: `ApiResult[GetWorkflowResponse, GetWorkflowErrorBody]`
- **Error**: `GetWorkflowErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetWorkflowResponse` | `amazon_codecatalyst/models/get_workflow_response.py` |
| `GetWorkflowErrorBody` | `amazon_codecatalyst/errors/get_workflow_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.operations.list_workflows

- **Route**: `POST /v1/spaces/{spaceName}/projects/{projectName}/workflows`
- **Auth**: `sigv4`
- **Signature**: `def list_workflows(space_name: str, project_name: str, *, next_token: str | None = None, max_results: int | None = None, body: V1SpacesProjectsWorkflowsRequest | V1SpacesProjectsWorkflowsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `space_name`, `project_name`
- **Params**: `space_name` — path `spaceName` · `project_name` — path `projectName` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `body` — JSON body
- **Returns (parsed)**: `ListWorkflowsResponse`
- **Returns (raw)**: `ApiResult[ListWorkflowsResponse, ListWorkflowsErrorBody]`
- **Error**: `ListWorkflowsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1SpacesProjectsWorkflowsRequest` | `amazon_codecatalyst/models/v1_spaces_projects_workflows_request.py` |
| `V1SpacesProjectsWorkflowsRequestDict` | `amazon_codecatalyst/models/v1_spaces_projects_workflows_request.py` |
| `ListWorkflowsResponse` | `amazon_codecatalyst/models/list_workflows_response.py` |
| `ListWorkflowsErrorBody` | `amazon_codecatalyst/errors/list_workflows_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

