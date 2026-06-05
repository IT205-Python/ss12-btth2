"""
PHÂN TÍCH INPUT / OUTPUT

1. Input

- Lựa chọn menu (1-7)
    + Kiểu dữ liệu: int

- Mã sổ tiết kiệm
    + Kiểu dữ liệu: string
    + Validation:
        * Không được trống
        * Không được trùng khi mở sổ
        * Chuẩn hóa bằng strip() và upper()

- Tên khách hàng
    + Kiểu dữ liệu: string
    + Validation:
        * Không được để trống

- Số tiền gửi
    + Kiểu dữ liệu: int
    + Validation:
        * Phải là số nguyên dương

- Kỳ hạn gửi
    + Kiểu dữ liệu: int
    + Validation:
        * Phải là số nguyên dương

- Lãi suất năm
    + Kiểu dữ liệu: float
    + Validation:
        * Phải lớn hơn 0

- Số tháng thực gửi
    + Kiểu dữ liệu: int
    + Validation:
        * Phải lớn hơn 0

--------------------------------------------------

2. Output

- Hiển thị danh sách sổ tiết kiệm
- Thông báo mở sổ thành công
- Thông báo cập nhật thành công
- Thông báo tất toán thành công
- Hiển thị tiền lãi dự kiến
- Hiển thị tiền nhận khi rút trước hạn
- Hiển thị các thông báo lỗi

--------------------------------------------------

ĐỀ XUẤT GIẢI PHÁP

- Dùng list chứa dictionary để lưu thông tin sổ tiết kiệm.
- Dùng while True để hiển thị menu liên tục.
- Dùng match case để xử lý chức năng.
- Dùng strip() và upper() để chuẩn hóa mã sổ.
- Dùng strip() để kiểm tra tên khách hàng.
- Dùng vòng lặp for để tìm kiếm sổ tiết kiệm theo mã.
- Dùng biến found để kiểm tra tìm thấy hay không.
- Dùng công thức tính lãi theo yêu cầu đề bài.
- Trạng thái sổ gồm:
    + active
    + closed

--------------------------------------------------

THIẾT KẾ THUẬT TOÁN

Bắt đầu

Khởi tạo danh sách saving_accounts

Lặp vô hạn:
    Hiển thị menu

    Nhập lựa chọn

    Nếu lựa chọn không hợp lệ:
        Báo lỗi
        Tiếp tục

    Nếu chọn 1:
        Hiển thị danh sách sổ

    Nếu chọn 2:
        Nhập thông tin sổ mới
        Kiểm tra hợp lệ
        Kiểm tra trùng mã
        Thêm vào danh sách

    Nếu chọn 3:
        Nhập mã sổ
        Tìm sổ
        Kiểm tra trạng thái
        Cập nhật thông tin

    Nếu chọn 4:
        Nhập mã sổ
        Tìm sổ
        Đổi trạng thái thành closed

    Nếu chọn 5:
        Nhập mã sổ
        Tính tiền lãi
        Hiển thị kết quả

    Nếu chọn 6:
        Nhập mã sổ
        Nhập số tháng thực gửi
        Kiểm tra rút trước hạn
        Tính lãi
        Hiển thị kết quả

    Nếu chọn 7:
        Kết thúc chương trình

Kết thúc
"""


saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:

    print("\n" + "=" * 70)
    print(f"{'HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK':^70}")
    print("=" * 70)
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-7): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 7:
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:

        case 1:

            if len(saving_accounts) == 0:
                print("Danh sách sổ tiết kiệm trống.")
                continue

            print("\nDanh sách sổ tiết kiệm:\n")

            i = 1
            for account in saving_accounts:
                print(
                    f"{i}. Mã sổ: {account['account_id']} | "
                    f"Khách hàng: {account['customer_name']} | "
                    f"Số tiền gửi: {account['balance']:,} | "
                    f"Kỳ hạn: {account['term_months']} tháng | "
                    f"Lãi suất: {account['interest_rate']}%/năm | "
                    f"Trạng thái: {account['status']}"
                )
                i += 1

        case 2:

            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            customer_name = input("Nhập tên khách hàng: ").strip()

            try:
                balance = int(input("Nhập số tiền gửi: "))
                term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
                interest_rate = float(input("Nhập lãi suất năm: "))
            except:
                print("Dữ liệu nhập không hợp lệ.")
                continue

            if customer_name == "":
                print("Tên khách hàng không được để trống.")
                continue

            found = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = True
                    break

            if found:
                print("Mã sổ tiết kiệm đã tồn tại.")
                continue

            if balance <= 0 or term_months <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ.")
                continue

            if interest_rate <= 0:
                print("Lãi suất không hợp lệ.")
                continue

            saving_accounts.append(
                {
                    "account_id": account_id,
                    "customer_name": customer_name,
                    "balance": balance,
                    "term_months": term_months,
                    "interest_rate": interest_rate,
                    "status": "active"
                }
            )

            print("Mở sổ tiết kiệm thành công.")

        case 3:

            account_id = input(
                "Nhập mã sổ tiết kiệm cần cập nhật: "
            ).strip().upper()

            found = False

            for account in saving_accounts:

                if account["account_id"] == account_id:

                    found = True

                    if account["status"] == "closed":
                        print("Sổ tiết kiệm đã tất toán.")
                        break

                    customer_name = input(
                        "Nhập tên khách hàng mới: "
                    ).strip()

                    try:
                        balance = int(
                            input("Nhập số tiền gửi mới: ")
                        )

                        term_months = int(
                            input("Nhập kỳ hạn mới theo tháng: ")
                        )

                        interest_rate = float(
                            input("Nhập lãi suất năm mới: ")
                        )

                    except:
                        print("Dữ liệu nhập không hợp lệ.")
                        break

                    if customer_name == "":
                        print("Tên khách hàng không được để trống.")
                        break

                    if balance <= 0 or term_months <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ.")
                        break

                    if interest_rate <= 0:
                        print("Lãi suất không hợp lệ.")
                        break

                    account["customer_name"] = customer_name
                    account["balance"] = balance
                    account["term_months"] = term_months
                    account["interest_rate"] = interest_rate

                    print("Cập nhật thành công.")
                    break

            if not found:
                print("Mã sổ tiết kiệm không tồn tại.")

        case 4:

            account_id = input(
                "Nhập mã sổ tiết kiệm cần tất toán/xóa: "
            ).strip().upper()

            found = False

            for account in saving_accounts:

                if account["account_id"] == account_id:

                    found = True

                    account["status"] = "closed"

                    print("Tất toán sổ tiết kiệm thành công.")
                    break

            if not found:
                print("Mã sổ tiết kiệm không tồn tại.")

        case 5:

            account_id = input(
                "Nhập mã sổ tiết kiệm cần tính lãi: "
            ).strip().upper()

            found = False

            for account in saving_accounts:

                if account["account_id"] == account_id:

                    found = True

                    if account["status"] == "closed":
                        print("Sổ tiết kiệm đã tất toán.")
                        break

                    interest_money = (
                        account["balance"]
                        * account["interest_rate"]
                        / 100
                        * account["term_months"]
                        / 12
                    )

                    total_money = (
                        account["balance"]
                        + interest_money
                    )

                    print(f"Tiền lãi dự kiến: {interest_money:,.0f}")
                    print(f"Tổng tiền nhận: {total_money:,.0f}")

                    break

            if not found:
                print("Mã sổ tiết kiệm không tồn tại.")

        case 6:

            account_id = input(
                "Nhập mã sổ tiết kiệm cần kiểm tra: "
            ).strip().upper()

            try:
                actual_months = int(
                    input("Nhập số tháng thực gửi: ")
                )
            except:
                print("Số tháng thực gửi không hợp lệ.")
                continue

            if actual_months <= 0:
                print("Số tháng thực gửi không hợp lệ.")
                continue

            found = False

            for account in saving_accounts:

                if account["account_id"] == account_id:

                    found = True

                    if account["status"] == "closed":
                        print("Sổ tiết kiệm đã tất toán.")
                        break

                    if actual_months < account["term_months"]:

                        applied_rate = 0.5

                        interest_money = (
                            account["balance"]
                            * applied_rate
                            / 100
                            * actual_months
                            / 12
                        )

                        total_money = (
                            account["balance"]
                            + interest_money
                        )

                        print("Khách hàng rút trước hạn.")
                        print(
                            f"Tiền lãi thực nhận: "
                            f"{interest_money:,.0f}"
                        )
                        print(
                            f"Tổng tiền nhận: "
                            f"{total_money:,.0f}"
                        )

                    else:

                        applied_rate = account["interest_rate"]

                        interest_money = (
                            account["balance"]
                            * applied_rate
                            / 100
                            * actual_months
                            / 12
                        )

                        total_money = (
                            account["balance"]
                            + interest_money
                        )

                        print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")
                        print(
                            f"Tiền lãi thực nhận: "
                            f"{interest_money:,.0f}"
                        )
                        print(
                            f"Tổng tiền nhận: "
                            f"{total_money:,.0f}"
                        )

                    break

            if not found:
                print("Mã sổ tiết kiệm không tồn tại.")

        case 7:

            print("Thoát chương trình thành công.")
            break

    