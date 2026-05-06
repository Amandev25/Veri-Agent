"""Reusable FastAPI dependencies.

Exposes settings as a typed dependency so route handlers can declare
``settings: SettingsDep`` and get an injected, cached :class:`Settings`.
"""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends

from veriagent.config.settings import Settings, get_settings

SettingsDep = Annotated[Settings, Depends(get_settings)]
