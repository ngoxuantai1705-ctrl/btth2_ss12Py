saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyen Van An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Tran Thi Binh",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    choice = input('''
===== HE THONG QUAN LY TAI KHOAN TIET KIEM TECHBANK =====
1. Xem danh sach so tiet kiem
2. Mo so tiet kiem moi
3. Cap nhat thong tin so tiet kiem
4. Tat toan hoac xoa so tiet kiem
5. Tinh lai du kien khi den han
6. Kiem tra dieu kien rut truoc han
7. Thoat chuong trinh
Chon chuc nang (1-7): ''').strip()

    match choice:
        case '1':
            print("\n--- DANH SACH SO TIET KIEM ---")
            if not saving_accounts:
                print("Danh sach so tiet kiem hien dang trong")
            else:
                for i in saving_accounts:
                    print(f"Ma so: {i['account_id']} | Ten KH: {i['customer_name']} | So du: {i['balance']:,} VND | Ky han: {i['term_months']} thang | Lai suat: {i['interest_rate']}% | Trang thai: {i['status']}")

        case '2':
            # Bay 1: Trung ma so
            new_account_id = input("Nhap ma so tiet kiem moi: ").strip().upper()
            is_duplicate = False
            for i in saving_accounts:
                if i["account_id"] == new_account_id:
                    is_duplicate = True
                    break
            if is_duplicate:
                print("Ma so tiet kiem da ton tai!")
                continue

            # Bay 2: Ten trong
            new_name = input("Nhap ten khach hang: ").strip()
            if not new_name:
                print("Ten khach hang khong duoc de trong")
                continue

            # Bay 3 & 4: So tien, ky han, lai suat khong hop le
            try:
                new_money = int(input("Nhap so tien gui: "))
                new_term = int(input("Nhap ky han (thang): "))
                if new_money <= 0 or new_term <= 0:
                    print("So tien gui hoac ky han khong hop le")
                    continue

                new_interest = float(input("Nhap lai suat (%/nam): "))
                if new_interest <= 0:
                    print("Lai suat khong hop le!")
                    continue
            except ValueError:
                print("Du lieu nhap vao phai la so hop le!")
                continue

            new_account = {
                "account_id": new_account_id,
                "customer_name": new_name,
                "balance": new_money,
                "term_months": new_term,
                "interest_rate": new_interest,
                "status": "active"
            }
            saving_accounts.append(new_account)
            print("Mo so tiet kiem thanh cong!")

        case '3':
            input_id = input("Nhap ma so tiet kiem can cap nhat: ").strip().upper()
            found_account = None
            for i in saving_accounts:
                if i["account_id"] == input_id:
                    found_account = i
                    break

            # Bay 5: Ma khong ton tai
            if found_account is None:
                print("Khong tim thay ma so tiet kiem")
                continue

            # Bay 6: Thao tac tren so da tat toan
            if found_account["status"] == "closed":
                print("Khong the thao tac voi so tiet kiem da tat toan")
                continue

            # Tien hanh cap nhat thong tin moi
            renew_name = input("Nhap ten moi: ").strip()
            if not renew_name:
                print("Ten khach hang khong duoc de trong")
                continue

            try:
                renew_money = int(input("Nhap so tien moi: "))
                renew_term = int(input("Nhap ky han moi (thang): "))
                if renew_money <= 0 or renew_term <= 0:
                    print("So tien gui hoac ky han khong hop le")
                    continue

                renew_interest = float(input("Nhap lai suat moi (%/nam): "))
                if renew_interest <= 0:
                    print("Lai suat khong hop le!")
                    continue
            except ValueError:
                print("Du lieu nhap vao phai la so hop le!")
                continue

            # Cap nhat du lieu
            found_account["customer_name"] = renew_name
            found_account["balance"] = renew_money
            found_account["term_months"] = renew_term
            found_account["interest_rate"] = renew_interest
            print("Cap nhat thong tin so tiet kiem thanh cong!")

        case '4':
            input_id = input("Nhap ma so tiet kiem can tat toan/xoa: ").strip().upper()
            found_account = None
            for i in saving_accounts:
                if i["account_id"] == input_id:
                    found_account = i
                    break

            # Bay 5: Kiem tra ton tai
            if found_account is None:
                print("Khong tim thay ma so tiet kiem")
                continue

            if found_account["status"] == "closed":
                print("So tiet kiem nay da duoc tat toan tu truoc!")
                continue

            # Cap nhat trang thai thanh "closed" (khong xoa khoi danh sach)
            found_account["status"] = "closed"
            print(f"Tat toan thanh cong! Trang thai so {input_id} da chuyen sang 'closed'.")

        case '5':
            input_id = input("Nhap ma so tiet kiem can tinh lai: ").strip().upper()
            found_account = None
            for i in saving_accounts:
                if i["account_id"] == input_id:
                    found_account = i
                    break

            # Bay 5: Kiem tra ton tai
            if found_account is None:
                print("Khong tim thay ma so tiet kiem")
                continue

            # Bay 6: Chi tinh lai cho so "active"
            if found_account["status"] == "closed":
                print("Khong the thao tac voi so tiet kiem da tat toan")
                continue

            # Cong thuc tinh lai du kien dung han
            balance = found_account["balance"]
            rate = found_account["interest_rate"]
            term = found_account["term_months"]

            interest = balance * rate / 100 * term / 12
            total_receive = balance + interest

            print("ket qua:")
            print(f"Tien goc: {balance:,} VND")
            print(f"Tien lai du kien: {interest:,} VND")
            print(f"Tong tien nhan khi den han: {total_receive:,} VND")

        case '6':
            input_id = input("Nhap ma so tiet kiem can kiem tra: ").strip().upper()
            found_account = None
            for i in saving_accounts:
                if i["account_id"] == input_id:
                    found_account = i
                    break

            # Bay 5: Kiem tra ton tai
            if found_account is None:
                print("Khong tim thay ma so tiet kiem")
                continue

            # Bay 6: Chi kiem tra so "active"
            if found_account["status"] == "closed":
                print("Khong the thao tac voi so tiet kiem da tat toan")
                continue

            # Bay 7: So thang thuc gui khong hop le
            try:
                actual_months = int(input("Nhap so thang thuc gui: "))
                if actual_months <= 0:
                    print("So thang thuc gui khong hop le!")
                    continue
            except ValueError:
                print("So thang thuc gui khong hop le!")
                continue

            balance = found_account["balance"]
            original_term = found_account["term_months"]

            # Kiem tra dieu kien rut truoc han hay dung han
            if actual_months < original_term:
                print("-> Ket qua: Khach hang rut TRUOC HAN.")
                applied_rate = 0.5  # Lai suat rut truoc han co dinh 0.5%/nam
            else:
                print("-> Ket qua: Khach hang DU DIEU KIEN huong lai dung han.")
                applied_rate = found_account["interest_rate"]

            # Cong thuc tinh thuc te
            interest_received = balance * applied_rate / 100 * actual_months / 12
            total_received = balance + interest_received

            print(f"Lai suat ap dung: {applied_rate}%/nam")
            print(f"Tien lai thuc nhan: {interest_received:,} VND")
            print(f"Tong tien thuc nhan: {total_received:,} VND")

        case '7':
            print("Cam on ban da su dung dich vu cua TechBank. Tam biet!")
            break

        case _:
            # Bay 8: Menu Validation
            print("Lua chon khong hop le, vui loi nhap lai")
