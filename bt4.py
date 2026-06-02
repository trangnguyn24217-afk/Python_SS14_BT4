student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]

def menu():
    print("""
        ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====
        1. Xem bảng điểm và học lực
        2. Cập nhật điểm thi sinh viên
        3. Báo cáo thống kê (Đỗ/Trượt)
        4. Tìm sinh viên Thủ khoa
        5. Thoát chương trình
        ======================================================
        """)

def get_rank(average_score):
    if average_score >= 8.0:
        return "Giỏi"
    elif average_score >= 6.5:
        return "Khá"
    elif average_score >= 5.0:
        return "Trung bình"
    else:
        return "Yếu"
# Xem bảng điểm và học lực
def display_grades(records):
    print("----- BẢNG ĐIỂM SINH VIÊN -----")
    for index, value in enumerate(records):
        avg = (records[index]["math"] + records[index]["physics"] + records[index]["chemistry"]) / 3
        rank = get_rank(avg)
        print(f"{index + 1}. [{records[index]["student_id"]}] {records[index]["name"]} | Toán: {records[index]["math"]} | Lý: {records[index]["physics"]} | Hoá: {records[index]["chemistry"]} | ĐTB: {avg} - {rank}")
    print("-------------------------------------")
    
# Cập nhật điểm thi của sinh viên
def update_student_score(records):
    findId = input("Nhập mã sinh viên cần cập nhật: ")
    found = False
    for i in range(len(records)):
        if findId == records[i]["student_id"]:
            found = True
            while True:
                mini_choose = input("1-Toán | 2-Lý  | 3-Hoá | 0-Thoát")
                match mini_choose:
                    case 1:
                        newScore = float("Nhập điểm mới: ")
                        records[i]["math"] = newScore
                        print(f"Đã cập nhật điểm Toán của sinh viên {records[i]["name"]} thành {records[i]["math"]}")
                    case 2:
                        newScore = float("Nhập điểm mới: ")
                        records[i]["physics"] = newScore
                        print(f"Đã cập nhật điểm Toán của sinh viên {records[i]["name"]} thành {records[i]["physics"]}")
                    case 3: 
                        newScore = float("Nhập điểm mới: ")
                        records[i]["chemistry"] = newScore
                        print(f"Đã cập nhật điểm Toán của sinh viên {records[i]["name"]} thành {records[i]["chemistry"]}")
                    case 0:
                        break
                    case _:
                        print("Lựa chọn không hợp lệ.Vui lòng nhập lại !")
        if not found:
            print("Không có học viên nào trong danh sách!")

def generate_report(records):
    total = len(records)
    if total == 0:
        print("Danh sách học viên trống!")
        return
    passed = 0
    failed = 0
    for student in records:
        avg = (student["math"] + student["english"]) / 2
        if avg >= 5.0:
            passed += 1
        else:
            failed += 1
    passed_percent = (passed / total) * 100
    failed_percent = (failed / total) * 100
    print("--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(f"Số lượng qua môn (ĐTB >= 5.0): {passed} sinh viên (Chiếm {passed_percent:.2f}%)")
    print(f"Số lượng trượt (ĐTB < 5.0): {failed} sinh viên (Chiếm {failed_percent:.2f}%)")

def find_valedictorian(records):
    if len(records) == 0:
        print("Danh sách học viên trống!")
        return
    valedictorian = records[0]
    for student in records:
        avg_current = (student["math"] + student["english"]) / 2
        avg_best    = (valedictorian["math"] + valedictorian["english"]) / 2

        if avg_current > avg_best:
            valedictorian = student

    best_avg = (valedictorian["math"] + valedictorian["english"]) / 2

    print("--- VINH DANH THỦ KHOA ---")
    print(f" Sinh viên: {valedictorian['name']} (Mã: {valedictorian['student_id']})")
    print(f" Điểm Trung Bình: {best_avg:.2f}")
    print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
while True:
    menu()
    choose = int(input("Mời nhập lựa chọn: "))
    match choose:
        case 1:
            display_grades(student_records)
        case 2:
            update_student_score(student_records)
        case 3:
            generate_report(student_records)
        case 4:
            find_valedictorian(student_records)
        case 5: 
            print("Chương trình kết thúc !!!!!")
            break
        case _:
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại !")
        