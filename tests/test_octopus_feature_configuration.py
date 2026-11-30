from datetime import timedelta

import pytest

from octopus_openfeature_provider import (
    OctopusFeatureConfiguration,
    OctopusFeatureProvider,
    ProductMetadata,
)


def test_sets_the_required_values() -> None:
    metadata = ProductMetadata("test-product")

    configuration = OctopusFeatureConfiguration("client-identifier", metadata)

    assert configuration.client_identifier == "client-identifier"
    assert configuration.product_metadata == metadata


def test_sets_defaults() -> None:
    configuration = OctopusFeatureConfiguration(
        "client-identifier", ProductMetadata("test-product")
    )

    assert configuration.server_uri == "https://features.octopus.com"
    assert configuration.cache_duration == timedelta(minutes=1)
    assert configuration.request_timeout == timedelta(seconds=10)
    assert configuration.release_version_override is None
    assert configuration.http_client is None


def test_optional_values_are_keyword_only() -> None:
    with pytest.raises(TypeError):
        OctopusFeatureConfiguration(  # type: ignore[call-arg]
            "client-identifier",
            ProductMetadata("test-product"),
            "https://features.example.com",
        )


def test_sets_the_server_uri() -> None:
    configuration = OctopusFeatureConfiguration(
        "client-identifier",
        ProductMetadata("test-product"),
        server_uri="https://features.example.com",
    )

    assert configuration.server_uri == "https://features.example.com"


@pytest.mark.parametrize(
    "name",
    [
        "OctoToggle__Url",
        "OCTOTOGGLE__URL",
        "OCTOPUS_FEATURES_URL",
        "OCTOPUS_FEATURE_FLAGS_URL",
        "OCTOPUS_SERVER_URL",
    ],
)
def test_ignores_server_uri_environment_variables(
    monkeypatch: pytest.MonkeyPatch, name: str
) -> None:
    # The server URI comes from the configuration only, so an environment
    # variable can't point an application somewhere else.
    monkeypatch.setenv(name, "https://example.com")

    configuration = OctopusFeatureConfiguration(
        "client-identifier", ProductMetadata("test-product")
    )
    provider = OctopusFeatureProvider(configuration)

    assert configuration.server_uri == "https://features.octopus.com"
    assert provider._configuration.server_uri == "https://features.octopus.com"
