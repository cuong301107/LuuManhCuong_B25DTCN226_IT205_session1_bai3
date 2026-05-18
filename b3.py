def print_medical_ticket(patient_name, medical_record_code, department):
    print("\n-------------- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---------------")
    print(f"Họ và tên bệnh nhân : {patient_name}")
    print(f"Mã bệnh án          : {medical_record_code}")
    print(f"Khoa/Phòng khám     : {department}")
    print("\nTrạng thái: TIẾP NHẬN THÀNH CÔNG")
    print("--------------------------------------------------------\n")


def main():
    print("--- HỆ THỐNG TIẾP NHẬN BỆNH ÁN - PHÒNG KHÁM ĐA KHOA ---\n")
    # insert
    patient_name = input("Nhập họ và tên bệnh nhân: ")
    medical_record_code = input("Nhập mã bệnh án (ví dụ: BN1024): ")
    department = input("Nhập Khoa/Phòng khám chỉ định: ")
    # render
    print_medical_ticket(patient_name, medical_record_code, department)


if __name__ == "__main__":
    main()
