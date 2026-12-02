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
BigQuery Storage Read API empty sessions, progress heartbeats, and offset resumption
====================================================================================

BigQuery Storage Read API sessions may return zero streams in `ReadSession.streams` when the
target table is empty or a `row_restriction` filter matches no rows. Check that the stream
list is non-empty before indexing into it and return an empty result when no streams are
present.

While reading a stream with `ReadRows`, the server may emit empty progress responses
(`row_count == 0` with no serialized row payload); ignore them and continue reading until the
stream completes rather than stopping early. If a transient disconnect (`UNAVAILABLE` or
retryable transport reset) interrupts `ReadRows` mid-stream, resume the same stream from the
exact count of rows already processed (`offset`) so remaining rows are fetched without
duplicates. Permanent errors such as `PERMISSION_DENIED` and `NOT_FOUND` are not retryable
and fail immediately.

- In `google.cloud.bigquery_storage_v1`, prefer the high-level `BigQueryReadClient` over the
  generated `services.big_query_read.BigQueryReadClient`: `BigQueryReadClient.read_rows()`
  returns a `ReadRowsStream` that tracks cumulative `row_count` and automatically resumes
  mid-stream `ServiceUnavailable` disconnects at the next `offset`, whereas the generated
  service client aborts without resuming.
- Check `if not session.streams:` before indexing `session.streams[0]`, and continue past
  empty progress messages (`row_count == 0`, which `ReadRowsStream.rows(session)` skips
  automatically) rather than terminating early; `PermissionDenied` and `NotFound` fail
  immediately without retry.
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
