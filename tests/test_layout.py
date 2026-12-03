import pytest

from core.render.canvas import Cell, ScreenBuffer
from core.render.layout import HexLayout, Span


def symbols(screen: ScreenBuffer) -> list[list[str]]:
    return [[cell.sym for cell in row] for row in screen.buffer]


def test_span_width_includes_both_edges() -> None:
    assert Span(y=0, left=-3, right=3).width == 7
    assert Span(y=0, left=0, right=0).width == 1


@pytest.mark.parametrize(('left', 'right'), [(1, 0), (5, 4)])
def test_span_rejects_inverted_bounds(left: int, right: int) -> None:
    with pytest.raises(ValueError):
        Span(y=0, left=left, right=right)


def test_span_fill_uses_left_right_and_row() -> None:
    screen = ScreenBuffer(11, 11)
    span = Span(y=1, left=-2, right=2)

    span.fill(Cell('#'), (5, 5), screen)

    assert symbols(screen)[6][3:8] == ['#'] * 5
    assert symbols(screen)[5] == [' '] * 11


def test_span_outline_draws_only_edges() -> None:
    screen = ScreenBuffer(11, 11)
    span = Span(y=1, left=-2, right=2)

    span.outline(Cell('#'), (5, 5), screen)

    assert symbols(screen)[6][3] == '#'
    assert symbols(screen)[6][7] == '#'
    assert symbols(screen)[6][4:7] == [' '] * 3
    assert symbols(screen)[5] == [' '] * 11


def test_span_outline_cap_fills_whole_row() -> None:
    screen = ScreenBuffer(11, 11)
    span = Span(y=1, left=-2, right=2, cap=True)

    span.outline(Cell('#'), (5, 5), screen)

    assert symbols(screen)[6][3:8] == ['#'] * 5


def test_span_text_centers_within_span() -> None:
    screen = ScreenBuffer(15, 15)
    span = Span(y=1, left=-4, right=4)

    span.text(Cell('.'), 'abc', (7, 7), screen)

    assert symbols(screen)[8][6:9] == ['a', 'b', 'c']
    assert symbols(screen)[7] == [' '] * 15


def test_span_text_left_alignment_starts_at_left_edge() -> None:
    screen = ScreenBuffer(15, 15)
    span = Span(y=1, left=-2, right=2)

    span.text(Cell('.'), 'ab', (7, 7), screen, align='left')

    assert symbols(screen)[8][5:7] == ['a', 'b']


def test_span_text_right_alignment_ends_at_right_edge() -> None:
    screen = ScreenBuffer(15, 15)
    span = Span(y=1, left=-2, right=2)

    span.text(Cell('.'), 'ab', (7, 7), screen, align='right')

    assert symbols(screen)[8][8:10] == ['a', 'b']


def test_span_text_truncates_to_span_width() -> None:
    screen = ScreenBuffer(15, 15)
    span = Span(y=0, left=-2, right=2)

    span.text(Cell('.'), 'abcdef', (7, 7), screen, align='left')

    assert symbols(screen)[7][5:10] == ['a', 'b', 'c', 'd', 'e']


def test_span_text_preserves_cell_colors() -> None:
    screen = ScreenBuffer(5, 5)
    span = Span(y=0, left=0, right=0)
    cell = Cell('.', fg=(1, 2, 3), bg=(4, 5, 6))

    span.text(cell, 'a', (2, 2), screen)

    assert screen.buffer[2][2] == Cell('a', fg=(1, 2, 3), bg=(4, 5, 6))


def test_layout_builds_symmetric_hex_spans() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5)

    assert [span.y for span in layout.spans] == [-3, -2, -1, 0, 1, 2, 3]
    assert [span.width for span in layout.spans] == [7, 9, 11, 13, 11, 9, 7]
    assert all(span.left == -span.right for span in layout.spans)


def test_layout_caps_only_first_and_last_rows() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5)

    assert layout.spans[0].cap is True
    assert layout.spans[-1].cap is True
    assert all(span.cap is False for span in layout.spans[1:-1])


def test_layout_text_rows_are_inset_from_span_edges() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5, text_padding=1)
    spans_by_y = {span.y: span for span in layout.spans}

    assert len(layout.text_rows) == 3

    for text_span in layout.text_rows:
        full_span = spans_by_y[text_span.y]
        assert text_span.left == full_span.left + 1
        assert text_span.right == full_span.right - 1


def test_layout_text_rows_are_vertically_centered() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5, text_rows=3)

    assert [span.y for span in layout.text_rows] == [-1, 0, 1]


def test_layout_center_text_row_is_widest() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5, text_rows=3)
    widest = max(layout.text_rows, key=lambda span: span.width)

    assert widest.y == 0


def test_layout_respects_text_padding() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5, text_padding=0)
    spans_by_y = {span.y: span for span in layout.spans}

    for text_span in layout.text_rows:
        full_span = spans_by_y[text_span.y]
        assert text_span.left == full_span.left
        assert text_span.right == full_span.right


def test_layout_without_text_rows() -> None:
    layout = HexLayout.build(radius=6, aspect_ratio=0.5, text_rows=0)

    assert not layout.text_rows


def test_layout_aspect_ratio_changes_height() -> None:
    flat = HexLayout.build(radius=6, aspect_ratio=0.5)
    tall = HexLayout.build(radius=6, aspect_ratio=1.0)

    assert len(tall.spans) > len(flat.spans)


@pytest.mark.parametrize('radius', (0, -1))
def test_layout_rejects_invalid_radius(radius: int) -> None:
    with pytest.raises(ValueError):
        HexLayout.build(radius=radius)


@pytest.mark.parametrize('aspect_ratio', (0.0, -0.5))
def test_layout_rejects_invalid_aspect_ratio(aspect_ratio: float) -> None:
    with pytest.raises(ValueError):
        HexLayout.build(radius=6, aspect_ratio=aspect_ratio)
