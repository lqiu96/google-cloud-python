# Copyright 2016 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Google Auth Library for Python.

Credential scoping, token caching, and refresh lifecycle
========================================================

OAuth 2.0 scoping behavior varies across Google Cloud credential types: service account keys require explicit OAuth 2.0 scopes (with self-signed JWT access disabled) when targeting regional or Private Service Connect endpoints that reject self-signed JWTs, whereas developer CLI login credentials (`authorized_user`) already carry fixed scopes and must not be forced through service-account-only scoping paths.

Credentials fetch access tokens lazily and cache them until near expiry, so share one credential instance across requests rather than reading uninitialized tokens on startup or recreating credentials per call. When an endpoint returns HTTP 401 (`invalid_token`), force a token refresh and retry once. For externally supplied bearer tokens, attach a refresh callback when available and reject expired static tokens locally without sending an expired `Authorization` header.

- Pass `scopes=` to `google.auth.default(scopes=...)` or call `google.auth.credentials.with_scopes_if_required(creds, scopes)` instead of calling `creds.with_scopes(...)` unconditionally, which raises `AttributeError` on `google.oauth2.credentials.Credentials` (`authorized_user` ADC). Keep `always_use_jwt_access=False` on `service_account.Credentials` when targeting regional endpoints that require OAuth 2.0 access tokens.
- Credentials start with `token=None` until refreshed; reuse a single `google.auth.transport.requests.AuthorizedSession(credentials)` across requests so tokens are fetched lazily, cached, and automatically refreshed on HTTP 401 responses.
- Pass `refresh_handler` (returning `(token, naive_utc_expiry)`) to `google.oauth2.credentials.Credentials(token=..., expiry=..., refresh_handler=...)` for refreshable external tokens; without `refresh_token` or `refresh_handler`, expired static credentials raise `RefreshError` locally in `before_request` before sending a request.
"""

import logging

from google.auth import version as google_auth_version
from google.auth._default import (
    default,
    load_credentials_from_dict,
    load_credentials_from_file,
)

__version__ = google_auth_version.__version__


__all__ = ["default", "load_credentials_from_file", "load_credentials_from_dict"]


# Set default logging handler to avoid "No handler found" warnings.
logging.getLogger(__name__).addHandler(logging.NullHandler())
