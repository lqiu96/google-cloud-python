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
"""Google Cloud Tasks v2 client library.

Key behavioral notes for :class:`CloudTasksClient`:

- **Task response views**: ``get_task`` and ``list_tasks`` default
  ``response_view`` to :attr:`Task.View.BASIC`, which omits payload bodies for
  both HTTP targets (``http_request.body``) and App Engine targets
  (``app_engine_http_request.body``). The flattened calls
  ``get_task(name=...)`` and ``list_tasks(parent=...)`` cannot pass
  ``response_view`` and therefore default to ``BASIC``; pass a
  :class:`GetTaskRequest` or :class:`ListTasksRequest` with
  ``response_view=Task.View.FULL`` (requiring ``cloudtasks.tasks.fullView``
  IAM permission) to retrieve payload bodies.
- **Task deduplication and tombstones**: Caller-assigned ``Task.name`` values
  deduplicate enqueues by raising
  :exc:`google.api_core.exceptions.AlreadyExists`. Deleted or completed task
  names remain tombstoned (typically 1 hour and up to 24 hours, or up to 9
  days on legacy queues), so rescheduling requires a new caller-assigned task
  name or omitting ``Task.name`` for a server-generated ID.
- **Retries and permanent errors**: ``create_task`` has no default retry
  policy in generated clients; retrying transient ``ServiceUnavailable`` on a
  named task may observe ``AlreadyExists`` if the first attempt succeeded
  before disconnecting. ``NotFound`` and ``PermissionDenied`` are permanent
  errors.
"""

import google.api_core as api_core

from google.cloud.tasks_v2 import gapic_version as package_version

__version__ = package_version.__version__

# PEP 0810: Explicit Lazy Imports
# Python 3.15+ natively intercepts and defers these imports.
# Developers can disable this behavior and force eager imports.
# For more information, see:
# https://docs.python.org/3.15/library/sys.html#sys.set_lazy_imports_filter
# Older Python versions safely ignore this variable.
__lazy_modules__ = {
    "google.cloud.tasks_v2.services.cloud_tasks",
    "google.cloud.tasks_v2.types.cloudtasks",
    "google.cloud.tasks_v2.types.cmek_config",
    "google.cloud.tasks_v2.types.queue",
    "google.cloud.tasks_v2.types.target",
    "google.cloud.tasks_v2.types.task",
}


from .services.cloud_tasks import CloudTasksAsyncClient, CloudTasksClient
from .types.cloudtasks import (
    BatchCreateTasksMetadata,
    BatchCreateTasksRequest,
    BatchCreateTasksResponse,
    BatchDeleteTasksMetadata,
    BatchDeleteTasksRequest,
    CreateQueueRequest,
    CreateTaskRequest,
    DeleteQueueRequest,
    DeleteTaskRequest,
    GetCmekConfigRequest,
    GetQueueRequest,
    GetTaskRequest,
    ListQueuesRequest,
    ListQueuesResponse,
    ListTasksRequest,
    ListTasksResponse,
    PauseQueueRequest,
    PurgeQueueRequest,
    ResumeQueueRequest,
    RunTaskRequest,
    UpdateCmekConfigRequest,
    UpdateQueueRequest,
)
from .types.cmek_config import CmekConfig
from .types.queue import Queue, RateLimits, RetryConfig, StackdriverLoggingConfig
from .types.target import (
    AppEngineHttpRequest,
    AppEngineRouting,
    HttpMethod,
    HttpRequest,
    HttpTarget,
    OAuthToken,
    OidcToken,
    PathOverride,
    QueryOverride,
    UriOverride,
)
from .types.task import Attempt, Task

__all__ = (
    "CloudTasksAsyncClient",
    "AppEngineHttpRequest",
    "AppEngineRouting",
    "Attempt",
    "BatchCreateTasksMetadata",
    "BatchCreateTasksRequest",
    "BatchCreateTasksResponse",
    "BatchDeleteTasksMetadata",
    "BatchDeleteTasksRequest",
    "CloudTasksClient",
    "CmekConfig",
    "CreateQueueRequest",
    "CreateTaskRequest",
    "DeleteQueueRequest",
    "DeleteTaskRequest",
    "GetCmekConfigRequest",
    "GetQueueRequest",
    "GetTaskRequest",
    "HttpMethod",
    "HttpRequest",
    "HttpTarget",
    "ListQueuesRequest",
    "ListQueuesResponse",
    "ListTasksRequest",
    "ListTasksResponse",
    "OAuthToken",
    "OidcToken",
    "PathOverride",
    "PauseQueueRequest",
    "PurgeQueueRequest",
    "QueryOverride",
    "Queue",
    "RateLimits",
    "ResumeQueueRequest",
    "RetryConfig",
    "RunTaskRequest",
    "StackdriverLoggingConfig",
    "Task",
    "UpdateCmekConfigRequest",
    "UpdateQueueRequest",
    "UriOverride",
)

api_core.check_python_version("google.cloud.tasks_v2")
api_core.check_dependency_versions("google.cloud.tasks_v2")
