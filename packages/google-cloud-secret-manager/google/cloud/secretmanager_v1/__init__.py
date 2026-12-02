# -*- coding: utf-8 -*-
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
"""Google Cloud Secret Manager API v1 client library.

Per-call headers, timeouts, and call contexts
===========================================

Per-request dynamic headers (such as tenant correlation headers and response field masks) and per-request timeouts must be attached on a fresh call context or per-call option for each RPC rather than mutating shared client settings or reusing a parent call context across concurrent calls.

Client-level header providers are static or evaluated once during client startup, and mutating or merging headers onto a reused call context causes cross-tenant leakage or duplicate header values across requests and retries. Keep transient errors such as UNAVAILABLE retryable within the call's timeout budget with identical single-value headers while failing fast on permanent NOT_FOUND and PERMISSION_DENIED errors.

- Pass a fresh per-call `metadata=[(key, value), ...]` list of lowercase `(key, value)` tuples on each RPC rather than mutating a shared list or setting static `client_options` headers (uppercase metadata keys raise `ValueError`).
- Pass per-call `timeout=<seconds>` directly on `access_secret_version(...)` without mutating shared client defaults, and keep `Retry` enabled for `ServiceUnavailable` (avoid `retry=None`) so transient errors retry cleanly with identical metadata while `NotFound` and `PermissionDenied` fail immediately.
"""

import google.api_core as api_core

from google.cloud.secretmanager_v1 import gapic_version as package_version

__version__ = package_version.__version__

# PEP 0810: Explicit Lazy Imports
# Python 3.15+ natively intercepts and defers these imports.
# Developers can disable this behavior and force eager imports.
# For more information, see:
# https://docs.python.org/3.15/library/sys.html#sys.set_lazy_imports_filter
# Older Python versions safely ignore this variable.
__lazy_modules__ = {
    "google.cloud.secretmanager_v1.services.secret_manager_service",
    "google.cloud.secretmanager_v1.types.resources",
    "google.cloud.secretmanager_v1.types.service",
}


from .services.secret_manager_service import (
    SecretManagerServiceAsyncClient,
    SecretManagerServiceClient,
)
from .types.resources import (
    CloudSqlSingleUserCredentials,
    CustomerManagedEncryption,
    CustomerManagedEncryptionStatus,
    Replication,
    ReplicationStatus,
    Rotation,
    Secret,
    SecretPayload,
    SecretVersion,
    Topic,
)
from .types.service import (
    AccessSecretVersionRequest,
    AccessSecretVersionResponse,
    AddSecretVersionRequest,
    CreateSecretRequest,
    DeleteSecretRequest,
    DestroySecretVersionRequest,
    DisableSecretVersionRequest,
    EnableManagedRotationRequest,
    EnableSecretVersionRequest,
    GetSecretRequest,
    GetSecretVersionRequest,
    ListSecretsRequest,
    ListSecretsResponse,
    ListSecretVersionsRequest,
    ListSecretVersionsResponse,
    RotateSecretRequest,
    UpdateSecretRequest,
)

__all__ = (
    "SecretManagerServiceAsyncClient",
    "AccessSecretVersionRequest",
    "AccessSecretVersionResponse",
    "AddSecretVersionRequest",
    "CloudSqlSingleUserCredentials",
    "CreateSecretRequest",
    "CustomerManagedEncryption",
    "CustomerManagedEncryptionStatus",
    "DeleteSecretRequest",
    "DestroySecretVersionRequest",
    "DisableSecretVersionRequest",
    "EnableManagedRotationRequest",
    "EnableSecretVersionRequest",
    "GetSecretRequest",
    "GetSecretVersionRequest",
    "ListSecretVersionsRequest",
    "ListSecretVersionsResponse",
    "ListSecretsRequest",
    "ListSecretsResponse",
    "Replication",
    "ReplicationStatus",
    "RotateSecretRequest",
    "Rotation",
    "Secret",
    "SecretManagerServiceClient",
    "SecretPayload",
    "SecretVersion",
    "Topic",
    "UpdateSecretRequest",
)

api_core.check_python_version("google.cloud.secretmanager_v1")
api_core.check_dependency_versions("google.cloud.secretmanager_v1")
