# Copyright 2014 Google LLC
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

"""Shortcut methods for getting set up with Google Cloud Storage.

You'll typically use these to get started with the API:

.. literalinclude:: snippets.py
    :start-after: START storage_get_started
    :end-before: END storage_get_started
    :dedent: 4

The main concepts with this API are:

- :class:`~google.cloud.storage.bucket.Bucket` which represents a particular
  bucket (akin to a mounted disk on a computer).

- :class:`~google.cloud.storage.blob.Blob` which represents a pointer to a
  particular entity in Cloud Storage (akin to a file path on a remote
  machine).

Signed URLs
~~~~~~~~~~~

:meth:`~google.cloud.storage.blob.Blob.generate_signed_url` defaults to V2
signatures unless ``version="v4"`` is specified explicitly. V4 signed URLs
enforce a maximum expiration of 7 days (604,800 seconds), validated locally
before signing.

In keyless environments without a local service account private key (such as
Compute Engine, Cloud Run, or user Application Default Credentials), pass both
``service_account_email`` and a refreshed ``access_token`` (or pass signing
credentials such as :class:`google.auth.impersonated_credentials.Credentials`)
to sign via the IAM Credentials ``signBlob`` API. Permission errors from
``signBlob`` are permanent and non-retryable.

For signed ``PUT`` upload URLs, pass ``content_type`` and any custom extension
headers (such as ``x-goog-meta-*``) in ``headers`` so they are bound into the
signature and accepted when callers send those headers.
"""

from google.cloud.storage.version import __version__  # isort: skip
from google.cloud.storage.batch import Batch
from google.cloud.storage.blob import Blob
from google.cloud.storage.bucket import Bucket
from google.cloud.storage.client import Client

__all__ = ["__version__", "Batch", "Blob", "Bucket", "Client"]
