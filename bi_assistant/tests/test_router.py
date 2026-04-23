from __future__ import annotations

import pytest

from bi_assistant.router import QueryRouter, RouteDecision, RouteType


def test_route_decision_shape() -> None:
    decision = RouteDecision(route=RouteType.ANALYTICS, reason="test")
    assert decision.route == RouteType.ANALYTICS
    assert decision.reason == "test"


def test_router_route_raises_not_implemented() -> None:
    router = QueryRouter()
    with pytest.raises(NotImplementedError):
        router.route("Show sales trends for West region")
