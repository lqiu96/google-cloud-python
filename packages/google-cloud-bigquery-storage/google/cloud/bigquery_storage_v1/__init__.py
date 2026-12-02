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
"""
BigQuery Storage Write API PENDING streams, offsets, and commit validation
==========================================================================

BigQuery Storage Write API `PENDING` streams buffer appended rows invisibly until the
stream is finalized and committed. Closing a write stream client releases only local
connection resources and does not finalize or commit a `PENDING` stream. Call
`FinalizeWriteStream` before calling `BatchCommitWriteStreams`, and always inspect the
commit response: `BatchCommitWriteStreams` returns a normal OK status even when per-stream
commit errors occur, leaving `commit_time` unset and populating `stream_errors`.

Supply explicit monotonic row offsets (`0, len(batch_0), ...`) when appending to user-created
`PENDING` streams so retried batches cannot produce duplicate rows. When a transient
disconnect occurs after the server already persisted a batch, retrying that batch at the same
offset returns `ALREADY_EXISTS` with `StorageError.OFFSET_ALREADY_EXISTS`, indicating those
rows are already stored and the caller can advance to subsequent batches. Permanent errors
such as `PERMISSION_DENIED` are not retryable and fail immediately.

- In `google.cloud.bigquery_storage_v1`, `AppendRowsStream.close()` only closes the local
  gRPC stream (raising `StreamClosedError` if called when `is_active` is `False`) and does
  not finalize or commit a `PENDING` stream. Call `BigQueryWriteClient.finalize_write_stream`
  before `batch_commit_write_streams`, and verify `response.stream_errors` is empty and
  `commit_time` is populated.
- `AppendRowsStream` does not automatically retry in-flight `AppendRowsFuture` requests when
  the stream disconnects with `ServiceUnavailable` (`PermissionDenied` is non-retryable). Set
  monotonic `AppendRowsRequest.offset` values so retried batches are deduplicated and treat
  `google.api_core.exceptions.AlreadyExists` (`OFFSET_ALREADY_EXISTS`) as already persisted.
"""

import google.api_core as api_core

from google.cloud.bigquery_storage_v1 import gapic_version as package_version

__version__ = package_version.__version__

# PEP 0810: Explicit Lazy Imports
# Python 3.15+ natively intercepts and defers these imports.
# Developers can disable this behavior and force eager imports.
# For more information, see:
# https://docs.python.org/3.15/library/sys.html#sys.set_lazy_imports_filter
# Older Python versions safely ignore this variable.
__lazy_modules__ = {
    "google.cloud.bigquery_storage_v1.services.big_query_read",
    "google.cloud.bigquery_storage_v1.services.big_query_write",
    "google.cloud.bigquery_storage_v1.types.annotations",
    "google.cloud.bigquery_storage_v1.types.arrow",
    "google.cloud.bigquery_storage_v1.types.avro",
    "google.cloud.bigquery_storage_v1.types.protobuf",
    "google.cloud.bigquery_storage_v1.types.storage",
    "google.cloud.bigquery_storage_v1.types.stream",
    "google.cloud.bigquery_storage_v1.types.table",
}


from google.cloud.bigquery_storage_v1 import client, types


class BigQueryReadClient(client.BigQueryReadClient):
    __doc__ = client.BigQueryReadClient.__doc__


class BigQueryWriteClient(client.BigQueryWriteClient):
    __doc__ = client.BigQueryWriteClient.__doc__


__all__ = (
    # google.cloud.bigquery_storage_v1
    "__version__",
    "types",
    # google.cloud.bigquery_storage_v1.client
    "BigQueryReadClient",
    "BigQueryWriteClient",
)

api_core.check_python_version("google.cloud.bigquery_storage_v1")
api_core.check_dependency_versions("google.cloud.bigquery_storage_v1")
