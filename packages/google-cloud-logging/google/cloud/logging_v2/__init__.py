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
Log entry query filters, ordering, and pagination
=================================================

Cloud Logging client libraries restrict log entry list queries to the past 24 hours by
default whenever the filter string does not already contain the substring `timestamp`
(case-insensitive). Include an explicit `timestamp` predicate in the filter when querying
historical entries older than 24 hours or when passing a manual page token across requests.

Log entry list queries return results in ascending timestamp order by default and paginate
across `next_page_token` (including possible empty intermediate pages while a token is
present). Request descending order (`timestamp desc`) explicitly when newest entries are
needed first, and consume every page until pagination finishes. Non-retryable RPC status
codes such as `PERMISSION_DENIED` fail immediately without retry.

- In `google.cloud.logging_v2`, `Client.list_entries` appends a rolling 24-hour
  `timestamp>=...` filter whenever `filter_` omits `"timestamp"` (case-insensitive) and
  defaults to ascending order unless `order_by=DESCENDING` (`"timestamp desc"`) is passed.
- `page_size` configures per-RPC batch size while the returned generator automatically
  follows `next_page_token` across all pages; `max_results` caps total returned entries
  across all pages and truncates remaining pages when set.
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
