import itertools

teams_list = []
match_schedule = []


def input_teams():
    """Nhập, chuẩn hóa và loại bỏ tên đội trùng lặp."""
    global teams_list, match_schedule

    print("--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")

    teams = [team.strip().upper() for team in raw_input.split(",")]

    unique_teams = []
    for team in teams:
        if team != "" and team not in unique_teams:
            unique_teams.append(team)

    teams_list = unique_teams
    match_schedule = []

    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")


def create_match_schedule():
    """Tạo lịch thi đấu vòng tròn một lượt bằng itertools.combinations."""
    global match_schedule

    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")

    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []

    match_schedule = []

    pairs = itertools.combinations(teams_list, 2)

    for team_a, team_b in pairs:
        match_schedule.append(f"{team_a} vs {team_b}")

    for index, match in enumerate(match_schedule, start=1):
        print(f"{index}. {match}")

    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

    return match_schedule


def create_match_ids():
    """Sinh mã trận đấu tự động từ danh sách trận đã tạo."""
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")

    if len(match_schedule) == 0:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return []

    match_ids = []

    for index, match in enumerate(match_schedule, start=1):
        team_a, team_b = match.split(" vs ")

        code_a = f"{team_a[0:3]:X<3}"
        code_b = f"{team_b[0:3]:X<3}"

        match_id = f"M{index:02d}-{code_a}-{code_b}"
        match_ids.append(match_id)

        print(f"Trận {index} ({match:<13}) -> ID: {match_id}")

    return match_ids


def show_menu():
    """Hiển thị menu chính."""
    print("============= ESPORTS MATCHMAKER =============")
    print("1. Nhập danh sách Đội tuyển")
    print("2. Tạo lịch thi đấu (Combinations)")
    print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
    print("4. Đóng hệ thống")
    print("==============================================")


def main():
    """Chạy chương trình chính."""
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            input_teams()

        elif choice == "2":
            create_match_schedule()

        elif choice == "3":
            create_match_ids()

        elif choice == "4":
            print("Đóng hệ thống. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


main()