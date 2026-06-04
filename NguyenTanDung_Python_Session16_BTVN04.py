# PHÂN TÍCH THIẾT KẾ HÀM

# --- find_patient_index(records, patient_id) ---
#   Tên hàm   : find_patient_index
#   Input     : records (List[str]) — danh sách hồ sơ dạng chuỗi
#               patient_id (str)   — mã BN cần tìm
#   Output    : int — index của bản ghi trong list nếu tìm thấy, -1 nếu không
#   Mô tả     : Duyệt từng chuỗi trong records, tách lấy phần đầu (mã BN),
#               so sánh (không phân biệt hoa/thường) với patient_id.
#               Dùng chung cho Chức năng 2 (kiểm tra trùng mã) và
#               Chức năng 3 (tìm bệnh nhân cần cập nhật).

# --- display_records(records) ---
#   Tên hàm   : display_records
#   Input     : records (List[str])
#   Output    : None — in ra màn hình
#   Mô tả     : Duyệt danh sách, tách từng chuỗi thành 4 thành phần,
#               in ra dạng bảng căn lề có đánh số thứ tự.

# --- add_patient(records) ---
#   Tên hàm   : add_patient
#   Input     : records (List[str]) — truyền tham chiếu
#   Output    : None — thêm trực tiếp vào records bằng .append()
#   Mô tả     : Nhập lần lượt Mã BN, Tên BN, Năm sinh, Chẩn đoán.
#               Chuẩn hóa từng trường, kiểm tra hợp lệ (trùng mã, năm sinh).
#               Dấu "-" trong Tên / Chẩn đoán phải được thay bằng khoảng trắng
#               trước khi lưu vì "-" là ký tự phân cách của hệ thống.
#               Ghép 4 thành phần lại thành 1 chuỗi rồi append vào records.

# --- update_diagnosis(records) ---
#   Tên hàm   : update_diagnosis
#   Input     : records (List[str]) — truyền tham chiếu
#   Output    : None — cập nhật trực tiếp phần tử tại index tìm được
#   Mô tả     : Nhập mã BN, dùng find_patient_index để tìm vị trí.
#               Nếu tìm thấy: tách chuỗi thành List, cập nhật phần tử cuối
#               (index 3 = chẩn đoán), ghép lại thành chuỗi mới, gán vào
#               records[index]. Phải làm vậy vì String là Immutable —
#               không thể sửa trực tiếp ký tự bên trong chuỗi.

# --- generate_age_report(records) ---
#   Tên hàm   : generate_age_report
#   Input     : records (List[str])
#   Output    : None — in ra màn hình
#   Mô tả     : Duyệt danh sách, tách lấy năm sinh (index 2), tính tuổi,
#               phân loại: Trẻ em (<16), Trưởng thành (16-60), Cao tuổi (>60).
#               In ra số lượng bệnh nhân từng nhóm.

# TRIỂN KHAI CODE
import datetime

# Năm hiện tại dùng để tính tuổi
CURRENT_YEAR = datetime.datetime.now().year

patient_records = [
    "BN001-Nguyen Van A-1985-Viem Phoi",
    "BN002-Tran Thi B-1990-Sot Xuat Huyet",
    "BN003-Le Van C-2015-Viem Phe Quan"
]


# Tìm chỉ mục bệnh nhân theo mã BN
def find_patient_index(records, patient_id):
    """
    Duyệt danh sách records, tách lấy mã BN (phần trước dấu - đầu tiên),
    so sánh với patient_id (không phân biệt hoa/thường).
    Trả về index nếu tìm thấy, -1 nếu không tìm thấy.
    """
    # Chuẩn hóa patient_id đầu vào để so sánh nhất quán
    target = patient_id.strip().upper()
    for i in range(len(records)):
        # Tách chuỗi theo dấu "-", lấy phần đầu tiên là mã BN
        # Dùng split("-", 3) giới hạn 4 phần để tránh tách nhầm tên có dấu -
        parts = records[i].split("-", 3)
        if parts[0].strip().upper() == target:
            return i
    return -1


# Xem danh sách hồ sơ bệnh án
def display_records(records):
    """
    Duyệt danh sách, tách từng chuỗi thành 4 thành phần và in ra dạng bảng.
    Nếu danh sách rỗng, thông báo chưa có hồ sơ.
    """
    print("--- DANH SÁCH BỆNH NHÂN " + "-" * 40)
    if len(records) == 0:
        print("Hệ thống hiện chưa có hồ sơ nào.")
    else:
        for i in range(len(records)):
            parts = records[i].split("-", 3)
            ma_bn    = parts[0]
            ten_bn   = parts[1]
            nam_sinh = parts[2]
            chan_doan = parts[3]
            print(f"{i + 1}. [{ma_bn}] {ten_bn:<20} | Năm sinh: {nam_sinh} | Chẩn đoán: {chan_doan}")
    print("-" * 64)


# Thêm hồ sơ bệnh nhân mới
def add_patient(records):
    """
    Nhập thông tin bệnh nhân, chuẩn hóa, kiểm tra hợp lệ rồi thêm vào records.
    Chuẩn hóa:
      - Mã BN  : strip() + upper()
      - Tên BN : thay "-" bằng khoảng trắng (vì "-" là ký tự phân cách), strip() + title()
      - Năm sinh: phải là số nguyên, trong khoảng 1900 đến năm hiện tại
      - Chẩn đoán: thay "-" bằng khoảng trắng, strip() + capitalize()
    Dùng hàm thích hợp để ghép 4 thành phần thành 1 chuỗi (dùng join hoặc f-string).
    """
    print("--- THÊM HỒ SƠ BỆNH NHÂN MỚI ---")

    ma_bn_raw = input("Nhập mã bệnh nhân: ")
    ma_bn = ma_bn_raw.strip().upper()
    if ma_bn == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(records, ma_bn) != -1:
        print("Mã bệnh nhân đã tồn tại!")
        return

    ten_bn_raw = input("Nhập tên bệnh nhân: ")
    ten_bn = ten_bn_raw.replace("-", " ").strip().title()
    if ten_bn == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        nam_sinh_raw = input("Nhập năm sinh: ")
        if not nam_sinh_raw.strip().isdigit():
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        nam_sinh = int(nam_sinh_raw.strip())
        if nam_sinh < 1900 or nam_sinh > CURRENT_YEAR:
            print("Năm sinh không hợp lệ, vui lòng nhập lại!")
            continue
        break  

    chan_doan_raw = input("Nhập chẩn đoán: ")
    chan_doan = chan_doan_raw.replace("-", " ").strip().capitalize()
    if chan_doan == "":
        print("Chẩn đoán không được để trống!")
        return

    new_record = f"{ma_bn}-{ten_bn}-{nam_sinh}-{chan_doan}"

    records.append(new_record)
    print("Thêm hồ sơ bệnh nhân thành công!")
    print(f"Sau khi chuẩn hóa, dữ liệu được lưu là:\n{new_record}")

# Cập nhật chẩn đoán theo Mã BN
def update_diagnosis(records):
    """
    Tìm bệnh nhân theo mã, cập nhật chẩn đoán mới.
    Vì String là Immutable, phải:
      1. Tách chuỗi gốc thành List (split)
      2. Cập nhật phần tử cuối (chẩn đoán)
      3. Ghép List lại thành chuỗi mới (join)
      4. Gán chuỗi mới vào đúng vị trí trong records
    """
    print("--- CẬP NHẬT CHẨN ĐOÁN THEO MÃ BN ---")

    ma_bn_raw = input("Nhập mã bệnh nhân cần cập nhật: ")
    ma_bn = ma_bn_raw.strip().upper()
    if ma_bn == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(records, ma_bn)

    if index == -1:
        print(f"Không tìm thấy bệnh nhân mang mã {ma_bn}!")
        return

    parts = records[index].split("-", 3)
    ten_bn    = parts[1]
    chan_doan_hien_tai = parts[3]

    print(f"Tìm thấy bệnh nhân: {ten_bn}")
    print(f"Chẩn đoán hiện tại: {chan_doan_hien_tai}")

    chan_doan_moi_raw = input("Nhập chẩn đoán mới: ")
    chan_doan_moi = chan_doan_moi_raw.replace("-", " ").strip().capitalize()
    if chan_doan_moi == "":
        print("Chẩn đoán không được để trống!")
        return

    parts[3] = chan_doan_moi
    records[index] = "-".join(parts)

    print("Cập nhật chẩn đoán thành công!")
    print(f"Dữ liệu mới được lưu:\n{records[index]}")

# Báo cáo phân loại theo độ tuổi
def generate_age_report(records):
    """
    Duyệt danh sách, tính tuổi từ năm sinh, phân loại bệnh nhân:
      - Trẻ em    : Tuổi < 16
      - Trưởng thành: 16 <= Tuổi <= 60
      - Người cao tuổi: Tuổi > 60
    In ra số lượng bệnh nhân từng nhóm.
    """
    print("--- BÁO CÁO PHÂN LOẠI THEO ĐỘ TUỔI ---")

    child_count  = 0   
    adult_count  = 0  
    senior_count = 0  

    for record in records:
        parts = record.split("-", 3)
        nam_sinh = int(parts[2])
        tuoi = CURRENT_YEAR - nam_sinh

        if tuoi < 16:
            child_count += 1
        elif tuoi <= 60:
            adult_count += 1
        else:
            senior_count += 1

    print(f"Trẻ em: {child_count} bệnh nhân")
    print(f"Trưởng thành: {adult_count} bệnh nhân")
    print(f"Người cao tuổi: {senior_count} bệnh nhân")
    print("-" * 40)


# Thoát chương trình
def exit_program():
    """Hiển thị thông báo tạm biệt."""
    print("Cảm ơn bác sĩ đã sử dụng hệ thống!")

def show_menu():
    """In menu chức năng chính."""
    print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI HOSPITAL =====")
    print("1. Xem danh sách hồ sơ bệnh án")
    print("2. Thêm hồ sơ bệnh nhân mới")
    print("3. Cập nhật chẩn đoán theo Mã BN")
    print("4. Báo cáo phân loại theo độ tuổi")
    print("5. Thoát chương trình")
    print("=" * 56)

def run():
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        if choice == "1":
            display_records(patient_records)
        elif choice == "2":
            add_patient(patient_records)
        elif choice == "3":
            update_diagnosis(patient_records)
        elif choice == "4":
            generate_age_report(patient_records)
        elif choice == "5":
            exit_program()
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

if __name__ == "__main__":
    run()