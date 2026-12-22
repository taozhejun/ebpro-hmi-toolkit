import pytest

from emtp_toolkit.carchive import CArchiveReader, CArchiveWriter
from emtp_toolkit.objects import CDrawObject
from emtp_toolkit.sections import _read_exotic_cpart_with_map_sync


@pytest.mark.parametrize("count", [1, 3, 62])
def test_compact_children_roundtrip(count):
    source = CArchiveWriter()
    source.write_class("CPartObject", 1)
    source.write_bytes(b"\x71" + bytes(32))
    for i in range(count):
        source.write_bytes(b"\x01\x80" + bytes([(0x70, 0x28, 0x48, 0x18)[i % 4]]) + bytes(141 + i % 2))
    source.write_object(CDrawObject.make_rect(0, 0, 50, 50))
    data = source.to_bytes()
    reader = CArchiveReader(data)
    reader.is_cmt_model = True
    parent = _read_exotic_cpart_with_map_sync(reader, 1)
    expected = 3 + (count if count > 1 else 0)
    assert len(reader.load_array) == expected
    draw = reader.read_object()
    writer = CArchiveWriter()
    writer.write_object(parent)
    writer.write_object(draw)
    assert writer.class_map["CDrawObject"] == expected
    assert writer.map_count == len(reader.load_array)
    assert writer.to_bytes() == data


def test_draw_class_88_after_compact_children():
    from emtp_toolkit.objects import CPartObject
    from emtp_toolkit.sections import _read_layer_objects_resilient

    source = CArchiveWriter()
    parent = CPartObject(0x71)
    parent._raw_payload = b"\x71" + bytes(32) + (b"\x01\x80\x70" + bytes(141)) * 62
    source.write_object(parent)
    source.map_count += 62  # independent fixture writer skips opaque children
    for _ in range(23):
        source.write_object(CPartObject.make_window_background())
    for _ in range(2):
        source.write_object(CDrawObject.make_rect(0, 0, 50, 50))
    assert source.class_map["CDrawObject"] == 88
    reader = CArchiveReader(source.to_bytes())
    reader.is_cmt_model = True
    objects = _read_layer_objects_resilient(reader, 26)
    assert reader.load_array[88].class_name == "CDrawObject"
    assert isinstance(objects[-1], CDrawObject)
    writer = CArchiveWriter()
    for obj in objects:
        writer.write_object(obj)
    assert writer.to_bytes() == source.to_bytes()
