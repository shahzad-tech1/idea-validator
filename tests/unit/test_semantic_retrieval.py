"""Optional real-model checks; set KB_EMBEDDING_PATH to run locally."""

import os

import pytest

from services.knowledge.semantic import encoder


@pytest.mark.skipif(not os.getenv("KB_EMBEDDING_PATH"), reason="Local embedding artifacts not provisioned")
def test_real_embedding_ranks_a_paraphrase_above_unrelated_shared_words():
    model = encoder(os.environ["KB_EMBEDDING_PATH"])
    query = model.encode("An application matching university students to project teammates")
    relevant = float(model.encode("Find project partners for university coursework") @ query)
    sports = float(model.encode("Track friends sports rankings") @ query)
    domains = float(model.encode("University students request spare domain names") @ query)
    assert relevant > sports + 0.15
    assert relevant > domains + 0.15
