# Copyright 2017, Google LLC All rights reserved.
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

"""Exceptions and status codes for Cloud Pub/Sub subscriber acknowledgment."""

from __future__ import absolute_import

from enum import Enum
from typing import Optional

from google.api_core.exceptions import GoogleAPICallError


class AcknowledgeStatus(Enum):
    """Status codes for acknowledgment, modack, and nack operations.

    Returned on success by ``ack_with_response().result()``,
    ``nack_with_response().result()``, and
    ``modify_ack_deadline_with_response().result()``, or attached as
    :attr:`AcknowledgeError.error_code` when a permanent server failure occurs
    on an exactly-once delivery subscription.

    Values:
        SUCCESS: The server confirmed the acknowledgment or lease update.
        PERMISSION_DENIED: The caller lacks permission to acknowledge or modify
            ack deadlines on the subscription (permanent; not retried).
        FAILED_PRECONDITION: Subscription state prevented the operation
            (permanent; not retried).
        INVALID_ACK_ID: The message's ack ID expired or is no longer valid
            (permanent; not retried).
        OTHER: Another permanent failure occurred; see
            :attr:`AcknowledgeError.info` for details.
    """

    SUCCESS = 1
    PERMISSION_DENIED = 2
    FAILED_PRECONDITION = 3
    INVALID_ACK_ID = 4
    OTHER = 5


class AcknowledgeError(GoogleAPICallError):
    """Error during ack/modack/nack operation on an exactly-once-enabled subscription.

    Raised immediately without retrying by ``future.result()`` on permanent
    acknowledgment failures from :meth:`Message.ack_with_response`,
    :meth:`Message.nack_with_response`, or
    :meth:`Message.modify_ack_deadline_with_response`.

    Attributes:
        error_code (AcknowledgeStatus): Permanent failure category:
            ``AcknowledgeStatus.INVALID_ACK_ID``,
            ``AcknowledgeStatus.PERMISSION_DENIED``,
            ``AcknowledgeStatus.FAILED_PRECONDITION``, or
            ``AcknowledgeStatus.OTHER``.
        info (Optional[str]): Optional additional server error details when
            ``error_code`` is ``AcknowledgeStatus.OTHER`` or metadata was
            supplied.
    """

    def __init__(self, error_code: AcknowledgeStatus, info: Optional[str]):
        self.error_code = error_code
        self.info = info
        message = None
        if info:
            message = str(self.error_code) + " : " + str(self.info)
        else:
            message = str(self.error_code)
        super(AcknowledgeError, self).__init__(message)


__all__ = ("AcknowledgeError",)
