class NetflixAccount:
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = None
        self.__plan = "Basic"
        self.profiles = []

    @property
    def password(self):
        return "********"

    @password.setter
    def password(self, value):
        if len(value) < 6:
            raise ValueError("Password is too short")
        self.__password = value

    @property
    def plan(self):
        return self.__plan

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email

    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit
        print(f"Đã cập nhật giới hạn Profile toàn hệ thống thành {cls.max_profiles}")

    def add_profile(self, profile_name):
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return
        self.profiles.append(profile_name)
        print(f"Đã thêm người xem: {profile_name}")

    def upgrade_plan(self, new_plan):
        if new_plan not in ("Basic", "Standard", "Premium"):
            print("Gói cước không hợp lệ. Chỉ chấp nhận: Basic, Standard, Premium")
            return
        self.__plan = new_plan
        print(f"Nâng cấp thành công. Gói cước hiện tại: {self.__plan}")

    def display_info(self):
        print(f"Email: {self.email}")
        print(f"Mật khẩu: {self.password}")
        print(f"Gói cước: {self.plan}")
        print(f"Danh sách người xem: {', '.join(self.profiles) if self.profiles else 'Chưa có'}")


current_account = None
while True:
    print('''===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================''')
    choice = input('Chọn chức năng (1-6): ').strip()
    match choice:
        case '1':
            print('--- ĐĂNG KÝ TÀI KHOẢN MỚI ---')
            email = input('Nhập email: ').strip()
            if not NetflixAccount.validate_email(email):
                print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")
                continue
            current_account = NetflixAccount(email)
            while True:
                password = input('Nhập mật khẩu (tối thiểu 6 ký tự): ').strip()
                try:
                    current_account.password = password
                    print('Đăng ký tài khoản thành công!')
                    break
                except ValueError as e:
                    print(f'Lỗi: {e}. Vui lòng nhập lại.')

        case '2':
            if current_account is None:
                print('Vui lòng đăng ký tài khoản trước (Chức năng 1)')
                continue
            print('--- THÔNG TIN TÀI KHOẢN ---')
            current_account.display_info()

        case '3':
            if current_account is None:
                print('Vui lòng đăng ký tài khoản trước (Chức năng 1)')
                continue
            print('--- THÊM NGƯỜI XEM ---')
            profile_name = input('Nhập tên người xem: ').strip()
            current_account.add_profile(profile_name)

        case '4':
            if current_account is None:
                print('Vui lòng đăng ký tài khoản trước (Chức năng 1)')
                continue
            print('--- NÂNG CẤP GÓI CƯỚC ---')
            print('Các gói: Basic / Standard / Premium')
            new_plan = input('Nhập gói cước mới: ').strip()
            current_account.upgrade_plan(new_plan)

        case '5':
            print('--- CẬP NHẬT CHÍNH SÁCH NETFLIX ---')
            try:
                new_limit = int(input('Nhập số lượng Profile tối đa mới: ').strip())
                if new_limit <= 0:
                    print('Giới hạn phải lớn hơn 0')
                else:
                    NetflixAccount.update_max_profiles(new_limit)
            except ValueError:
                print('Vui lòng nhập số nguyên hợp lệ')

        case '6':
            print('Cảm ơn bạn đã sử dụng Netflix!')
            break

        case _:
            print('Lựa chọn không hợp lệ, vui lòng chọn từ 1-6')