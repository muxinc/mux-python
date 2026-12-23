# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Generic, TypeVar, Optional, cast
from typing_extensions import override

from ._base_client import BasePage, PageInfo, BaseSyncPage, BaseAsyncPage

__all__ = [
    "SyncPageWithTotal",
    "AsyncPageWithTotal",
    "SyncPageWithTimeframe",
    "AsyncPageWithTimeframe",
    "SyncBasePage",
    "AsyncBasePage",
    "SyncCursorPage",
    "AsyncCursorPage",
]

_T = TypeVar("_T")


class SyncPageWithTotal(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]
    total_row_count: Optional[int] = None
    timeframe: Optional[List[int]] = None
    limit: Optional[int] = None
    """Number of assets returned in this response. Default value is 100."""

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class AsyncPageWithTotal(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]
    total_row_count: Optional[int] = None
    timeframe: Optional[List[int]] = None
    limit: Optional[int] = None
    """Number of assets returned in this response. Default value is 100."""

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class SyncPageWithTimeframe(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]
    timeframe: Optional[List[int]] = None
    page: Optional[int] = None
    limit: Optional[int] = None
    """Number of items returned in this response."""

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        current_page = self.page
        if current_page is None:
            current_page = 1

        return PageInfo(params={"page": current_page + 1})


class AsyncPageWithTimeframe(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]
    timeframe: Optional[List[int]] = None
    page: Optional[int] = None
    limit: Optional[int] = None
    """Number of items returned in this response."""

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        current_page = self.page
        if current_page is None:
            current_page = 1

        return PageInfo(params={"page": current_page + 1})


class SyncBasePage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class AsyncBasePage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        last_page = cast("int | None", self._options.params.get("page")) or 1

        return PageInfo(params={"page": last_page + 1})


class SyncCursorPage(BaseSyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]
    next_cursor: Optional[str] = None

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_cursor = self.next_cursor
        if not next_cursor:
            return None

        return PageInfo(params={"cursor": next_cursor})


class AsyncCursorPage(BaseAsyncPage[_T], BasePage[_T], Generic[_T]):
    data: List[_T]
    next_cursor: Optional[str] = None

    @override
    def _get_page_items(self) -> List[_T]:
        data = self.data
        if not data:
            return []
        return data

    @override
    def next_page_info(self) -> Optional[PageInfo]:
        next_cursor = self.next_cursor
        if not next_cursor:
            return None

        return PageInfo(params={"cursor": next_cursor})
