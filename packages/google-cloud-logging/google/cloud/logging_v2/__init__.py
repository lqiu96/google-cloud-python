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
from __future__ import absolute_import

"""
Asynchronous buffering, flushing on exit, and synchronous writes
================================================================

Cloud Logging client libraries buffer asynchronous log writes in memory and dispatch them
in background batches. Unflushed entries are lost when a short-lived process exits unless
the logger, handler, or client is flushed or closed before shutdown.

Asynchronous writes return before the `WriteLogEntries` RPC completes and report delivery
failures asynchronously rather than returning them to the caller. Use the synchronous write
path for entries that must reach the backend before the call returns and must surface
non-retryable RPC errors such as `PERMISSION_DENIED` immediately without retry.

- In `google.cloud.logging_v2`, `CloudLoggingHandler` defaults to `BackgroundThreadTransport`,
  which enqueues records on a daemon thread that drops unsent entries on exit unless
  `handler.flush()`, `handler.close()`, or `client.close()` runs, and logs RPC failures
  internally rather than raising them to the caller.
- Calling `Logger.log_struct` / `Logger.log_text` directly or configuring
  `CloudLoggingHandler(..., transport=SyncTransport)` sends each entry synchronously and
  raises non-retryable `GoogleAPICallError` exceptions such as `PermissionDenied`
  immediately without retry.
"""

import google.api_core as api_core

from google.cloud.logging_v2 import gapic_version as package_version

__version__ = package_version.__version__

from google.cloud.logging_v2 import handlers, types
from google.cloud.logging_v2.client import Client
from google.cloud.logging_v2.entries import (
    LogEntry,
    ProtobufEntry,
    StructEntry,
    TextEntry,
    logger_name_from_path,
)
from google.cloud.logging_v2.logger import Batch, Logger
from google.cloud.logging_v2.metric import Metric
from google.cloud.logging_v2.resource import Resource
from google.cloud.logging_v2.sink import Sink

ASCENDING = "timestamp asc"
"""Query string to order by ascending timestamps."""
DESCENDING = "timestamp desc"
"""Query string to order by descending timestamps."""
_instrumentation_emitted = False
"""Flag for whether instrumentation info has been emitted"""


__all__ = (
    "__version__",
    "ASCENDING",
    "Batch",
    "Client",
    "DESCENDING",
    "handlers",
    "logger_name_from_path",
    "Logger",
    "LogEntry",
    "Metric",
    "ProtobufEntry",
    "Resource",
    "Sink",
    "StructEntry",
    "TextEntry",
    "types",
)

api_core.check_python_version("google.cloud.logging_v2")
api_core.check_dependency_versions("google.cloud.logging_v2")
