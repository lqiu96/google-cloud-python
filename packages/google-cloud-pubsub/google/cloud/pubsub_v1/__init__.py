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

"""Google Cloud Pub/Sub v1 client library.

Provides :class:`PublisherClient`, :class:`SubscriberClient`, and
:class:`SchemaServiceClient`.

Exactly-Once Delivery and Message Acknowledgment
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:meth:`~google.cloud.pubsub_v1.subscriber.message.Message.ack` is
fire-and-forget and discards server acknowledgment errors. On subscriptions
with exactly-once delivery enabled, call
:meth:`~google.cloud.pubsub_v1.subscriber.message.Message.ack_with_response`
and wait on ``.result()`` to confirm
:attr:`~google.cloud.pubsub_v1.subscriber.exceptions.AcknowledgeStatus.SUCCESS`
before treating a message as settled. Permanent acknowledgment failures raise
:class:`~google.cloud.pubsub_v1.subscriber.exceptions.AcknowledgeError`
immediately without retrying, with ``error_code`` set to an
:class:`~google.cloud.pubsub_v1.subscriber.exceptions.AcknowledgeStatus` value
(``INVALID_ACK_ID``, ``PERMISSION_DENIED``, ``FAILED_PRECONDITION``, or
``OTHER``).

When message processing fails transiently, explicitly call ``message.nack()``
or ``message.nack_with_response()`` to release the lease immediately for
redelivery rather than leaving the message unacknowledged.
"""

from __future__ import absolute_import

from google.cloud.pubsub_v1 import publisher, subscriber, types
from google.pubsub_v1.services import schema_service


class PublisherClient(publisher.Client):
    __doc__ = publisher.Client.__doc__


class SubscriberClient(subscriber.Client):
    __doc__ = subscriber.Client.__doc__


class SchemaServiceClient(schema_service.client.SchemaServiceClient):
    __doc__ = schema_service.client.SchemaServiceClient.__doc__


__all__ = ("types", "PublisherClient", "SubscriberClient", "SchemaServiceClient")
