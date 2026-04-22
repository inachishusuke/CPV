"""Desktop renderer behavior for point-cloud scenes."""

from src.platform.desktop.renderer import (
    DesktopRenderFrame,
    DesktopRenderer,
    RenderedPoint,
    ScreenSpaceBoundsOverlay,
)
from src.platform.desktop.viewer_state import DesktopViewerState

__all__ = [
    "DesktopRenderFrame",
    "DesktopRenderer",
    "DesktopViewerState",
    "RenderedPoint",
    "ScreenSpaceBoundsOverlay",
]
