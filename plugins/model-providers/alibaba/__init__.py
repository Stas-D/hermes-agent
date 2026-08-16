"""Alibaba Cloud DashScope provider profile."""

from providers import register_provider
from providers.base import ProviderProfile


class AlibabaProfile(ProviderProfile):
    """DashScope request-specific controls.

    DashScope's OpenAI-compatible endpoint exposes thinking as a body option.
    Keep the default untouched; only an explicit per-call disabled reasoning
    configuration emits the opt-out used by bounded semantic extraction.
    """

    def build_api_kwargs_extras(
        self, *, reasoning_config: dict | None = None, **context
    ) -> tuple[dict, dict]:
        if reasoning_config is None:
            return {}, {}
        return {"enable_thinking": bool(reasoning_config.get("enabled", True))}, {}


alibaba = AlibabaProfile(
    name="alibaba",
    aliases=("dashscope", "alibaba-cloud", "qwen-dashscope"),
    env_vars=("DASHSCOPE_API_KEY",),
    base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
)

register_provider(alibaba)
