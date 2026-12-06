from __future__ import annotations

import logging
from abc import ABC, abstractmethod

from clarivo_crawler.core.enums import Platform
from clarivo_crawler.core.settings import Settings
from clarivo_crawler.core.state_store import StateStore
from clarivo_crawler.core.utils import polite_sleep


class BaseCrawler(ABC):
    platform: Platform

    def __init__(self, settings: Settings, fresh: bool = False):
        self.settings = settings
        self.out_dir = settings.platform_dir(self.platform)
        self.state = StateStore(self.out_dir / "state.json")
        if fresh:
            self.state.reset()
        self.log = logging.getLogger(f"clarivo_crawler.{self.platform.value}")

    def sleep(self) -> None:
        polite_sleep(self.settings.delay_min, self.settings.delay_max)

    @abstractmethod
    def run(self) -> None: ...
