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

"""Google OAuth 2.0 Library for Python.

OIDC ID token acquisition, refresh, and verification
====================================================

Google OpenID Connect (OIDC) ID tokens authenticate callers to audience-validated targets such as Cloud Run or IAP. Service accounts and Compute Engine metadata mint tokens for a requested target audience, whereas CLI user credentials (`authorized_user`) cannot mint arbitrary-audience ID tokens directly and require service account impersonation via the IAM Credentials API (`generateIdToken`).

ID token credentials fetch tokens lazily on first refresh or request and cache them until near expiry; when a target service rejects a token with HTTP 401 (`invalid_token`), refresh the credential and retry once. Server-side verification must check the cryptographic signature against Google's matching public certificate endpoint as well as expiration (`exp`), expected `aud`, and a trusted Google issuer (`https://accounts.google.com` or `accounts.google.com`).

- `google.oauth2.id_token.fetch_id_token_credentials` supports service account JSON files and Compute Engine metadata (`format=full`) but raises `DefaultCredentialsError` for `authorized_user` ADC; fall back to `google.auth.default()` wrapped in `impersonated_credentials.Credentials` and `impersonated_credentials.IDTokenCredentials`.
- ID token credentials start with `token` set to `None` until `refresh(request)` runs; use `google.auth.transport.requests.AuthorizedSession` to fetch and cache tokens lazily and automatically refresh and retry on HTTP 401 responses.
- `verify_oauth2_token` fetches Google's X.509 certificate map (`https://www.googleapis.com/oauth2/v1/certs`) and validates both `iss` and `aud` when `audience` is provided; `verify_token` does not check `iss`, skips `aud` when `audience` is `None`, and requires `pyjwt` for JWKS (`v3/certs`) URLs.
"""
