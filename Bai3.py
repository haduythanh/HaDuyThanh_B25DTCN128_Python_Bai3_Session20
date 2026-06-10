import logging

logging.basicConfig(
    level=logging.INFO,
    filename="hathanh.log",
    format="[%(asctime)s,%(msecs)03d] - [%(levelname)s] - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed",
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    },
]


def display_matches(match_list):
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")
    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    header = (f"{'Mã trận':<10} | {'Đội A':<15} | {'Đội B':<15} | {'Tỷ số':<7} | {'Trạng thái'}")
    print(header)
    print("-" * len(header))

    for match in match_list:
        score_str = f"{match['score_a']}-{match['score_b']}"
        print(
            f"{match['match_id']:<10} | "
            f"{match['team_a']:<15} | "
            f"{match['team_b']:<15} | "
            f"{score_str:<7} | "
            f"{match['status']}"
        )

    logging.info("User viewed the match list.")


def add_match(match_list):
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        print("Mã trận đấu không được để trống.")
        logging.warning("User tried to add a match with empty match ID.")
        return

    for match in match_list:
        if match["match_id"].upper() == match_id.upper():
            print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
            logging.warning(f"Match ID {match_id} already exists.")
            return

    team_a = input("Nhập tên Đội A: ").strip()
    if not team_a:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    team_b = input("Nhập tên Đội B: ").strip()
    if not team_b:
        print("Tên đội không được để trống.")
        logging.warning("User tried to add a match with empty team name.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending",
    }

    match_list.append(new_match)
    print(f"\nThành công: Đã thêm trận đấu {match_id}.")
    logging.info(f"Match {match_id} added successfully")


def _get_valid_score(team_label):
    """Hàm bổ trợ để nhập điểm và bẫy lỗi số nguyên >= 0"""
    while True:
        try:
            score_input = input(f"Nhập điểm {team_label}: ").strip()
            score = int(score_input)
            if score < 0:
                print("Điểm số phải lớn hơn hoặc bằng 0.")
                logging.error(f"Negative score input detected: {score}")
                continue
            return score
        except ValueError as e:
            print("Điểm số phải là số nguyên. Vui lòng nhập lại.")
            logging.error(f"Invalid score input. Error: {e}")


def update_score(match_list):
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận đấu cần cập nhật: ").strip()

    target_match = None
    for match in match_list:
        if match["match_id"].upper() == match_id.upper():
            target_match = match
            break

    if not target_match:
        print(f"Không tìm thấy trận đấu mang mã {match_id}.")
        logging.warning(
            f"User tried to update non-existing match {match_id}"
        )
        return

    print(
        f"\nTrận đấu: {target_match['team_a']} vs {target_match['team_b']} "
        f"({target_match['status']})"
    )

    score_a = _get_valid_score("Đội A")
    score_b = _get_valid_score("Đội B")

    new_status = "Completed"
    if score_a == 0 and score_b == 0:
        confirm = (input("Tỷ số đang là 0-0. Trọng tài có xác nhận trận đã hoàn thành không? (y/n): ").strip().lower())
        if confirm != "y":
            new_status = "Pending"

    target_match["score_a"] = score_a
    target_match["score_b"] = score_b
    target_match["status"] = new_status

    print(f"\nThành công: Đã cập nhật tỷ số trận đấu {match_id}.")
    logging.info(f"Match {match_id} score updated successfully")


def determine_winner(match):
    """Helper Function: Xác định đội thắng cuộc hoặc trạng thái trận đấu"""
    if match["status"] == "Pending":
        return "Not Started"

    if match["score_a"] > match["score_b"]:
        return match["team_a"]
    elif match["score_b"] > match["score_a"]:
        return match["team_b"]
    else:
        return "Draw"


def generate_report(match_list):
    print("\n--- BÁO CÁO THỐNG KÊ GIẢI ĐẤU ---")

    completed_matches = [
        m for m in match_list if m["status"] == "Completed"
    ]

    if not completed_matches:
        print("Chưa có trận đấu nào hoàn thành.")
    else:
        for match in completed_matches:
            winner = determine_winner(match)
            print(
                f"{match['match_id']}: {match['team_a']} {match['score_a']}-"
                f"{match['score_b']} {match['team_b']} | Kết quả: {winner}"
            )

    print(f"\nTổng số trận đã hoàn thành: {len(completed_matches)}")
    logging.info("User generated tournament report.")


def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU RIKKEI ESPORTS =====")
        print("1. Hiển thị lịch thi đấu & Kết quả")
        print("2. Thêm trận đấu mới")
        print("3. Cập nhật tỷ số trận đấu")
        print("4. Báo cáo thống kê")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            display_matches(matches)
        elif choice == "2":
            add_match(matches)
        elif choice == "3":
            update_score(matches)
        elif choice == "4":
            generate_report(matches)
        elif choice == "5":
            print("Đang đóng hệ thống... Tạm biệt!")
            logging.info("System shutting down. Program exited.")
            break
        else:
            print("Chức năng không hợp lệ! Vui lòng chọn lại từ 1 đến 5.")
if __name__ == "__main__":
    main()