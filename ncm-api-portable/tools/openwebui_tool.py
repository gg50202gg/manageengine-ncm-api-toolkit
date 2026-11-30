"""
title: ManageEngine NCM REST API
description: Search, inspect and call the 492 ManageEngine Network Configuration Manager REST APIs.
version: 1.0.0
requirements:
"""
# Open WebUI → Workspace → Tools → "+" → paste this file → Save, then set the Valves.
# TOOLKIT_DIR must point to the unzipped ncm-api-portable folder *as seen by the Open WebUI
# server/container* (e.g. mount it with  -v /opt/ncm-api-portable:/app/ncm-api-portable ).

import os
import sys

from pydantic import BaseModel, Field


class Tools:
    class Valves(BaseModel):
        TOOLKIT_DIR: str = Field("/app/ncm-api-portable", description="Path to the ncm-api-portable folder")
        NCM_BASE_URL: str = Field("http://localhost:8060", description="NCM server URL")
        NCM_API_KEY: str = Field("", description="NCM REST API key")
        NCM_INSECURE: bool = Field(False, description="Skip TLS verification (self-signed cert)")
        NCM_READ_ONLY: bool = Field(True, description="Block every API that changes data")

    def __init__(self):
        self.valves = self.Valves()

    def _dispatch(self, name: str, args: dict) -> str:
        os.environ["NCM_BASE_URL"] = self.valves.NCM_BASE_URL
        os.environ["NCM_API_KEY"] = self.valves.NCM_API_KEY
        os.environ["NCM_INSECURE"] = "1" if self.valves.NCM_INSECURE else ""
        os.environ["NCM_READ_ONLY"] = "1" if self.valves.NCM_READ_ONLY else ""
        tools_dir = os.path.join(self.valves.TOOLKIT_DIR, "tools")
        if tools_dir not in sys.path:
            sys.path.insert(0, tools_dir)
        from ncm_tools import dispatch

        return dispatch(name, args)

    def ncm_search(self, keywords: str, category: str = "") -> str:
        """
        Search the ManageEngine NCM REST APIs by English keywords (e.g. "backup failure", "unmanaged device").
        Returns anchor, HTTP method, path and whether the API changes data. Use before ncm_show / ncm_call.
        :param keywords: Space-separated English keywords
        :param category: Optional category: Device, Backup, Compliance, Config, Configlets, Reports, Settings, Tags, EOL, PAM, ...
        """
        return self._dispatch("ncm_search", {"keywords": keywords, "category": category or None})

    def ncm_show(self, api: str) -> str:
        """
        Show the full spec of one NCM API: parameters, grid columns, example URL, sample response.
        :param api: API anchor from ncm_search
        """
        return self._dispatch("ncm_show", {"api": api})

    def ncm_call(self, api: str, params_json: str = "{}", confirm: bool = False) -> str:
        """
        Call the NCM server. For APIs that change data, first describe the change and get the user's
        explicit confirmation in their next message, then call with confirm=true. Never set confirm=true otherwise.
        :param api: API anchor from ncm_search
        :param params_json: Query parameters as a JSON object string, e.g. {"rows": 100, "page": 1}
        :param confirm: true ONLY after the user explicitly confirmed this exact data-changing call
        """
        return self._dispatch("ncm_call", {"api": api, "params": params_json, "confirm": confirm})
