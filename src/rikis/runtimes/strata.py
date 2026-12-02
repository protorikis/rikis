# Copyright 2026 Protorikis
# SPDX-License-Identifier: Apache-2.0

from rikis.runtimes.base import Runtime


class StrataRuntime(Runtime):
    """Strata engine (MoE inference with expert offload to RAM): the standard OpenAI-compatible API, nothing to override."""
