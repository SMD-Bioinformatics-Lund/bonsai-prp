"""Tests for resolving the sample id when uploading with --only."""

from types import SimpleNamespace

import pytest
from bonsai_libs.api_client.core.exceptions import NotFoundError

from prp.bonsai.service import BonsaiUploadService


class FakeStore:
    def __init__(self):
        self.saved = []

    def load(self, workflow_id, external_id):
        return None

    def save(self, state):
        self.saved.append(state)


class FakeClient:
    def __init__(self, samples):
        self.samples = samples
        self.lookups = []

    def get_sample_by_external_id(self, external_id, *, headers=None):
        self.lookups.append(external_id)
        if external_id not in self.samples:
            raise NotFoundError("not found", status=404, body="")
        return {"sample_id": self.samples[external_id]}


def _results(sample_id):
    return SimpleNamespace(sample_id=sample_id, analysis_results=[], annotation_tracks=[])


def _service(client, **kwargs):
    return BonsaiUploadService(client=client, state_store=FakeStore(), **kwargs)


def test_only_uses_internal_id_of_existing_sample():
    client = FakeClient({"RUN_1": "uuid-1"})
    result = _service(client).upload_sample(_results("RUN_1"), force=True, only={"shigatyper"})
    assert result.sample_id == "uuid-1"


def test_only_falls_back_to_manifest_id_when_not_an_external_id():
    client = FakeClient({})
    result = _service(client).upload_sample(_results("uuid-9"), force=True, only={"shigatyper"})
    assert result.sample_id == "uuid-9"


def test_only_dry_run_does_not_call_the_api():
    client = FakeClient({"RUN_1": "uuid-1"})
    result = _service(client, dry_run=True).upload_sample(
        _results("RUN_1"), force=True, only={"shigatyper"}
    )
    assert client.lookups == []
    assert result.sample_id == "dry-run-sample-id"
