def validate_gender(gender_input):
    clean_input = gender_input.strip().lower()
    if clean_input == "nam" or clean_input == "nu":
        return True
    return False

def find_patient_index(patient_list, patient_id):
    clean_id = patient_id.strip().upper()
    for index in range(len(patient_list)):
        if patient_list[index][0] == clean_id:
            return index
    return -1

def display_patients(patient_list):
    print("\n----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return
        
    serial_number = 1
    for patient in patient_list:
        print(f"{serial_number}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")
        serial_number = serial_number + 1

def add_patient(patient_list):
    print("\n----- TIẾP NHẬN BỆNH NHÂN MỚI -----")
    
    while True:
        id_input = input("Nhập mã bệnh nhân: ").strip()
        patient_id = id_input.upper()
        if patient_id == "":
            print("Lỗi: Mã bệnh nhân không được để trống!")
            continue
            
        if find_patient_index(patient_list, patient_id) != -1:
            print(f"Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
            continue
        break
        
    while True:
        name_input = input("Nhập tên bệnh nhân: ").strip()
        if name_input == "":
            print("Lỗi: Tên bệnh nhân không được để trống!")
            continue
        patient_name = " ".join(name_input.split()).title()
        break
        
    while True:
        gender_input = input("Nhập giới tính (Nam/Nu): ").strip()
        if not validate_gender(gender_input):
            print("Giới tính không hợp lệ, vui lòng nhập lại!")
            continue
        patient_gender = "Nam" if gender_input.lower() == "nam" else "Nu"
        break
        
    while True:
        disease_input = input("Nhập chẩn đoán bệnh: ").strip()
        if disease_input == "":
            print("Lỗi: Chẩn đoán bệnh không được để trống!")
            continue
        patient_disease = disease_input.capitalize()
        break
        
    new_patient = [patient_id, patient_name, patient_gender, patient_disease]
    patient_list.append(new_patient)
    print("\nTiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("\n----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")
    if len(patient_list) == 0:
        print("Danh sách hiện đang trống, không thể cập nhật!")
        return
        
    search_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip()
    index = find_patient_index(patient_list, search_id)
    
    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {search_id.upper()}.")
        return
        
    target_patient = patient_list[index]
    print(f"Tìm thấy bệnh nhân: {target_patient[1]}")
    print(f"Chẩn đoán hiện tại: {target_patient[3]}")
    
    while True:
        new_disease_input = input("Nhập chẩn đoán mới: ").strip()
        if new_disease_input == "":
            print("Lỗi: Chẩn đoán bệnh không được để trống!")
            continue
        new_disease = new_disease_input.capitalize()
        break
        
    patient_list[index][3] = new_disease
    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("\n----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")
    if len(patient_list) == 0:
        print("Danh sách hiện đang trống!")
        return
        
    keyword = input("Nhập từ khóa tên bệnh: ").strip().lower()
    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return
        
    print("Kết quả tìm kiếm:")
    match_count = 0
    serial_number = 1
    
    for patient in patient_list:
        if keyword in patient[3].lower():
            print(f"{serial_number}. Mã: {patient[0]} | Tên: {patient[1]} | Giới tính: {patient[2]} | Bệnh: {patient[3]}")
            serial_number = serial_number + 1
            match_count = match_count + 1
            
    if match_count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")
        
    print(f"\nCó tổng cộng {match_count} bệnh nhân mắc bệnh liên quan đến \"{keyword}\".")

def main():
    patients = [
        ["BN001", "Nguyễn Văn A", "Nam", "Viêm phổi"],
        ["BN002", "Trần Thị B", "Nữ", "Sốt xuất huyết"]
    ]
    
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====")
        print("1. Hiển thị danh sách bệnh nhân")
        print("2. Tiếp nhận bệnh nhân mới")
        print("3. Cập nhật chẩn đoán bệnh theo mã BN")
        print("4. Tìm kiếm và thống kê theo tên bệnh")
        print("5. Thoát chương trình")
        print("=============================================")
        
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        if choice == "1":
            display_patients(patients)
        elif choice == "2":
            add_patient(patients)
        elif choice == "3":
            update_diagnosis(patients)
        elif choice == "4":
            search_by_disease(patients)
        elif choice == "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống! Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")

main()