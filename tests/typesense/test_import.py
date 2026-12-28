from asyncio import run
from collections.abc import AsyncGenerator
from unittest.mock import AsyncMock

import pytest

from papilio_ts._import import ImportItem, ImportSource, import_documents


async def collect(target: AsyncMock, documents: ImportSource) -> list[ImportItem]:
    results = import_documents(
        target, documents, action="upsert", chunk_size=2, dirty_values="reject"
    )
    return [item async for item in results]


@pytest.mark.parametrize("stream", [False, True])
def test_import_preserves_order_and_partial_failures(stream: bool) -> None:
    rows = [{"id": str(i)} for i in range(5)]

    async def source() -> AsyncGenerator[dict[str, str], None]:
        for row in rows:
            yield row

    target = AsyncMock()
    ok = [{"success": True, **row} for row in rows]
    failed = {"success": False, "code": 400, "error": "invalid"}
    target.import_.side_effect = [ok[:2], [failed, ok[3]], ok[4:]]
    result = run(collect(target, source() if stream else iter(rows)))
    calls = target.import_.await_args_list
    assert [call.args[0] for call in calls] == [rows[:2], rows[2:4], rows[4:]]
    assert [item.id for item in result] == [row["id"] for row in rows]
    assert result[2] == ImportItem(2, False, "2", 400, "invalid")


def test_incomplete_import_response_is_not_silently_truncated() -> None:
    target = AsyncMock()
    target.import_.return_value = []
    with pytest.raises(RuntimeError, match="wrong number"):
        run(collect(target, [{"id": "1"}]))
