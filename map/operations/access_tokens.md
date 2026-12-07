<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessTokens — operations

Accessor: `client.access_tokens` · Source: `amazon_codecatalyst/apis/access_tokens.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_tokens.create_access_token

- **Route**: `PUT /v1/accessTokens`
- **Auth**: `sigv4`
- **Signature**: `def create_access_token(*, body: V1AccessTokensRequest | V1AccessTokensRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateAccessTokenResponse`
- **Returns (raw)**: `ApiResult[CreateAccessTokenResponse, CreateAccessTokenErrorBody]`
- **Error**: `CreateAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1AccessTokensRequest` | `amazon_codecatalyst/models/v1_access_tokens_request.py` |
| `V1AccessTokensRequestDict` | `amazon_codecatalyst/models/v1_access_tokens_request.py` |
| `CreateAccessTokenResponse` | `amazon_codecatalyst/models/create_access_token_response.py` |
| `CreateAccessTokenErrorBody` | `amazon_codecatalyst/errors/create_access_token_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.access_tokens.delete_access_token

- **Route**: `DELETE /v1/accessTokens/{id}`
- **Auth**: `sigv4`
- **Signature**: `def delete_access_token(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteAccessTokenErrorBody]`
- **Error**: `DeleteAccessTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteAccessTokenErrorBody` | `amazon_codecatalyst/errors/delete_access_token_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

### client.access_tokens.list_access_tokens

- **Route**: `POST /v1/accessTokens`
- **Auth**: `sigv4`
- **Signature**: `def list_access_tokens(*, body: V1AccessTokensRequestListAccessTokens | V1AccessTokensRequestListAccessTokensDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ListAccessTokensResponse`
- **Returns (raw)**: `ApiResult[ListAccessTokensResponse, ListAccessTokensErrorBody]`
- **Error**: `ListAccessTokensErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `V1AccessTokensRequestListAccessTokens` | `amazon_codecatalyst/models/v1_access_tokens_request_list_access_tokens.py` |
| `V1AccessTokensRequestListAccessTokensDict` | `amazon_codecatalyst/models/v1_access_tokens_request_list_access_tokens.py` |
| `ListAccessTokensResponse` | `amazon_codecatalyst/models/list_access_tokens_response.py` |
| `ListAccessTokensErrorBody` | `amazon_codecatalyst/errors/list_access_tokens_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

