from trang_thai_xe import VehicleBoard


def test_update_existing_vehicle_does_not_increase_size():
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1001", "Đang sạc")
    board.put("XE1001", "Đang chở khách")

    assert board.get("XE1001") == "Đang chở khách"
    assert board.size() == 1
    assert len(board._buckets[board._index("XE1001")]) == 1


def test_colliding_vehicles_are_kept_separately():
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Sẵn sàng")
    board.put("XE1009", "Đang chở khách")

    assert board._index("XE1001") == board._index("XE1009") == 5
    assert board.get("XE1001") == "Sẵn sàng"
    assert board.get("XE1009") == "Đang chở khách"
    assert board.size() == 2
    assert len(board._buckets[5]) == 2


def test_get_returns_default_when_code_is_missing():
    board = VehicleBoard()

    assert board.get("XE9999", "Không tìm thấy") == "Không tìm thấy"


def test_count_status_counts_current_status_only():
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1001", "Đang sạc")
    board.put("XE1001", "Đang chở khách")
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Đang chở khách")

    assert board.count_status("Sẵn sàng") == 1
    assert board.count_status("Đang chở khách") == 1
    assert board.count_status("Đang sạc") == 0
    assert board.size() == 2


def test_scenario_matches_expected_result():
    board = VehicleBoard()
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Sẵn sàng")
    board.put("XE1002", "Đang sạc")
    board.put("XE1001", "Đang chở khách")
    board.put("XE1001", "Sẵn sàng")
    board.put("XE1009", "Đang chở khách")

    assert board.get("XE1001") == "Sẵn sàng"
    assert board.get("XE1009") == "Đang chở khách"
    assert board.size() == 3
    assert board.count_status("Sẵn sàng") == 1
    assert board.count_status("Đang chở khách") == 1
    assert board._buckets[5] == [
        ["XE1001", "Sẵn sàng"],
        ["XE1009", "Đang chở khách"],
    ]
