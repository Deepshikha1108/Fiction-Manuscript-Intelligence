"""Live check that the configured LLM answers. Skipped unless RUN_LIVE_LLM=1.

Costs one request. CI never runs it (no key there), so tests stay free and deterministic.
"""

import os
import time

import httpx
import pytest

from manuscript.config import Settings

pytestmark = [
    pytest.mark.live,
    pytest.mark.skipif(
        os.getenv("RUN_LIVE_LLM") != "1", reason="set RUN_LIVE_LLM=1 to call the real LLM"
    ),
]


def test_llm_replies():
    s = Settings()
    key = s.llm_api_key.get_secret_value()
    if not key or not s.llm_model:
        pytest.skip("LLM_API_KEY or LLM_MODEL not set")

    url = f"{s.llm_base_url.rstrip('/')}/chat/completions"
    body = {
        "model": s.llm_model,
        "messages": [{"role": "user", "content": "Reply with the single word OK"}],
        "max_tokens": 20,
        "temperature": 0,
    }
    for _ in range(3):  # free tiers sometimes answer 429/503 when busy
        r = httpx.post(url, headers={"Authorization": f"Bearer {key}"}, json=body, timeout=60)
        if r.status_code not in (429, 503):
            break
        time.sleep(5)

    assert r.status_code == 200, f"LLM returned HTTP {r.status_code}"
    assert r.json()["choices"], "no choices in LLM reply"
