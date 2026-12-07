<!-- Generated file — do not edit; regenerated with the SDK. -->

# UserDetails — operations

Accessor: `client.user_details` · Source: `amazon_codecatalyst/apis/user_details.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.user_details.get_user_details

- **Route**: `GET /userDetails`
- **Auth**: `sigv4`
- **Signature**: `def get_user_details(*, id_: str | None = None, user_name: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — query `id` · `user_name` — query `userName`
- **Returns (parsed)**: `GetUserDetailsResponse`
- **Returns (raw)**: `ApiResult[GetUserDetailsResponse, GetUserDetailsErrorBody]`
- **Error**: `GetUserDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetUserDetailsResponse` | `amazon_codecatalyst/models/get_user_details_response.py` |
| `GetUserDetailsErrorBody` | `amazon_codecatalyst/errors/get_user_details_error.py` |
| `ValidationException` | `amazon_codecatalyst/models/validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_codecatalyst/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_codecatalyst/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_codecatalyst/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_codecatalyst/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_codecatalyst/models/throttling_exception.py` |

