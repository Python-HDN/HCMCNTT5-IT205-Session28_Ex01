from abc import ABC, abstractmethod

class BaseEmployee (ABC):
    company_name = "Rikkei Education"
    base_salary_rate = 3000000
    
    def __init__(self, employee_code, full_name):
        self._employee_code = employee_code
        self.full_name = full_name
        self.__working_hours = 0.0
        
    @property
    def employee_code (self):
        return self._employee_code
    
    @property
    def full_name (self):
        return self._full_name
    
    @full_name.setter
    def full_name(self, value):
        if not value or not value.strip():
            raise ValueError("Họ và tên không được để trống.")
        
        self._full_name = " ".join(value.strip().split()).upper()
        
    @property
    def working_hours (self):
        return self.__working_hours
    
    def _add_working_hours (self, hours):
        if hours <= 0:
            raise ValueError ("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0")
        
        self.__working_hours += hours
        
    @abstractmethod
    def calculate_salary (self):
        pass
    
    @abstractmethod
    def validate_employee_code (emp_code):
        if isinstance (emp_code, str) and len (emp_code) == 10 and emp_code.startswith("RKE"):
            return True
        return False
    
    @classmethod
    def update_base_salary_rate (cls, new_rate):
        if new_rate <= 0:
            raise ValueError ("Mức lương cơ sở phải lớn hơn 0.")
        cls.base_salary_rate = new_rate
        
    def __add__ (self, other):
        if not isinstance (other, BaseEmployee):
            return NotImplemented
        return self.working_hours < other.working_hours
    
    def __lt__(self, other):
        if not isinstance (other, BaseEmployee):
            return NotImplemented
        
        return self.working_hours < other.working_hours
    
class Lecturer (BaseEmployee):
    def __init__(self, employee_code, full_name):
        super().__init__(employee_code, full_name)
        self.teaching_slots = 0
        
    def calculate_salary(self):
        return (self.working_hours * self.base_salary_rate) + (self.teaching_slots * 500000)
    
    def update_kpi (self, progress):
        if progress <=0:
            raise ValueError ("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        print (f"[KPI Lecturer]: Đã cập nhật tiến độ hoàn thành chương trình đạt {progress}%.")
        
    def conduct_class (self):
        self.teaching_slots += 1
        self._add_working_hours(2)
        
class AdmissionStaff (BaseEmployee):
    def __init__(self, employee_code, full_name, kpi_target = 100000000, **kwargs):
        super().__init__(employee_code, full_name)
        self.revenue_generated = 0.0
        self.kpi_target = kpi_target
        
    def calculate_salary(self):
        return (self.working_hours *self.base_salary_rate) + (self.revenue_generated * 0.05)
    
    def update_kpi (self, progress):
        if progress <=0:
            raise ValueError ("Số liệu cập nhật không được nhỏ hơn hoặc bằng 0.")
        self.revenue_generated += progress
        
        
class HybridManager(Lecturer, AdmissionStaff):
    def __init__(self, employee_code, full_name, kpi_target=100000000, **kwargs):
        super().__init__(employee_code=employee_code, full_name=full_name, kpi_target=kpi_target, **kwargs)

    def calculate_salary(self):
        base_component = self.working_hours * self.base_salary_rate
        lecturer_bonus = self.teaching_slots * 500000
        admission_commission = self.revenue_generated * 0.05
        return base_component + lecturer_bonus + admission_commission

    def update_kpi(self, progress):
        if progress <= 0:
            raise ValueError("Số liệu cập nhật hiệu suất không được nhỏ hơn hoặc bằng 0.")
        AdmissionStaff.update_kpi(self, progress)
        
        
class VietcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống VCB Corporate]: Đang kết nối tới cổng chi trả Rikkei...")
        print(f"Giải ngân thành công số tiền: {amount:,.0f} VND tới nhân sự {employee.employee_code}.")

class TechcombankCorporateService:
    def transfer_salary(self, employee, amount):
        print("[Hệ thống TCB Business]: Đang thiết lập đường truyền an toàn SSL...")
        print(f"Hệ thống TCB đã chuyển khoản thành công {amount:,.0f} VND vào thẻ nhân sự {employee.employee_code}.")

def execute_payroll(payment_service, employee, amount):
    if not hasattr(payment_service, "transfer_salary") or not callable(getattr(payment_service, "transfer_salary")):
        raise AttributeError("Cổng dịch vụ ngân hàng doanh nghiệp không hợp lệ hoặc chưa được liên kết liên thông kỹ thuật.")
    
    payment_service.transfer_salary(employee, amount)
    
    
def main():
    employees = []
    current_employee = None
    try:
        sample_staff = AdmissionStaff("RKE0099999", "NGUYEN VAN AN")
        sample_staff._add_working_hours(180)
        employees.append(sample_staff)
    except Exception:
        pass

    while True:
        print("\n===== RIKKEI EDUCATION HR SIMULATOR PRO =====")
        print(f"Nhân sự đang chọn: {current_employee.full_name if current_employee else 'Chưa chọn'} "
              f"[{current_employee.__class__.__name__ if current_employee else 'N/A'}]")
        print("1. Tuyển dụng nhân sự mới (Khởi tạo & Chọn làm Active)")
        print("2. Xem thông tin chi tiết & Kiểm tra thứ tự kế thừa (MRO)")
        print("3. Ghi nhận công nhật & Cập nhật KPI (Tính đa hình)")
        print("4. Tổng hợp quỹ lương và ngân sách chi trả")
        print("5. Kiểm tra gộp giờ làm việc & So sánh hiệu suất (Overloading)")
        print("6. Giải ngân lương qua Cổng thanh toán đối tác (Duck Typing)")
        print("7. Thoát chương trình")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-7): ").strip()
        
        if choice == "1":
            print("\n--- CHỌN LOẠI NHÂN SỰ KHỞI TẠO ---")
            print("1. Lecturer (Giảng viên chuyên trách)")
            print("2. Admission Staff (Nhân viên Tuyển sinh)")
            print("3. Hybrid Manager (Quản lý kiêm Giảng dạy)")
            
            type_choice = input("Chọn loại nhân sự (1-3): ").strip()
            emp_code = input("Nhập mã nhân sự 10 ký tự: ").strip()
            full_name = input("Nhập họ và tên: ").strip()
            
            try:
                if type_choice == "1":
                    new_emp = Lecturer(emp_code, full_name)
                    print("Tuyển dụng Giảng viên thành công!")
                elif type_choice == "2":
                    new_emp = AdmissionStaff(emp_code, full_name)
                    print("Tuyển dụng Nhân viên Tuyển sinh thành công!")
                elif type_choice == "3":
                    new_emp = HybridManager(emp_code, full_name)
                    print("Tuyển dụng Quản lý Hybrid thành công!")
                else:
                    print("Lựa chọn loại nhân sự không hợp lệ!")
                    continue
                
                new_emp._add_working_hours(160)
                employees.append(new_emp)
                current_employee = new_emp
                
            except Exception as e:
                print(f"\n[LỖI] Khởi tạo thất bại: {e}")
                
        elif choice == "2":
            if not current_employee:
                print("[CẢNH BÁO] Vui lòng tuyển dụng hoặc lựa chọn một nhân sự active trước!")
                continue
                
            print("\n--- THÔNG TIN NHÂN SỰ HIỆN TẠI ---")
            print(f"Loại nhân sự: {current_employee.__class__.__name__}")
            print(f"Mã nhân sự: {current_employee.employee_code}")
            print(f"Họ và tên: {current_employee.full_name}")
            print(f"Số giờ làm việc: {current_employee.working_hours} giờ")
            
            if isinstance(current_employee, Lecturer):
                print(f"Số ca đã dạy: {current_employee.teaching_slots} ca")
            if isinstance(current_employee, AdmissionStaff):
                print(f"Doanh số mang về: {current_employee.revenue_generated:,.0f} VND")
                
            print("\n[MRO CHECK] Thứ tự tìm kiếm phương thức:")
            mro_list = [cls.__name__ for cls in current_employee.__class__.__mro__]
            print(" -> ".join(mro_list))

        elif choice == "3":
            if not current_employee:
                print("[CẢNH BÁO] Chưa có nhân sự hoạt động.")
                continue
                
            print("\n--- GHI NHẬN CÔNG NHẬT & HIỆU SUẤT ---")
            print("1. Ghi nhận tham gia đứng lớp (Chỉ dành cho Giảng viên/Hybrid)")
            print("2. Cập nhật tiến độ KPI / Doanh số")
            
            task_choice = input("Chọn tác vụ (1-2): ").strip()
            
            try:
                if task_choice == "1":
                    if isinstance(current_employee, Lecturer):
                        current_employee.conduct_class()
                        print(f"Ghi nhận thành công! Số ca dạy hiện tại: {current_employee.teaching_slots} ca.")
                    else:
                        print("[TỪ CHỐI] Nhân sự hiện tại không có chức năng giảng dạy!")
                elif task_choice == "2":
                    val = float(input("Nhập giá trị hiệu suất hoặc Doanh số mới: ").strip())
                    current_employee.update_kpi(val) 
                    print("\nCập nhật KPI thành công!")
                else:
                    print("Tác vụ không hợp lệ!")
            except Exception as e:
                print(f"\n[LỖI BẪY DỮ LIỆU - BẪY 2]: {e}")

        elif choice == "4":
            if not current_employee:
                print("[CẢNH BÁO] Không có dữ liệu nhân sự tính toán.")
                continue
                
            print("\n--- CHI TIẾT QUỸ LƯƠNG NHÂN SỰ ---")
            total_salary = current_employee.calculate_salary() 
            print(f"Nhân sự: {current_employee.full_name}")
            print(f"Tổng lương thực nhận tháng này: {total_salary:,.0f} VND")

        elif choice == "5":
            if not current_employee:
                print("[CẢNH BÁO] Cần chọn một nhân sự active để làm gốc so sánh.")
                continue
                
            print("\n--- ĐỒNG BỘ & SO SÁNH GIỜ CÔNG (OPERATOR OVERLOADING) ---")
            for idx, emp in enumerate(employees):
                print(f"[{idx}] Mã: {emp.employee_code} - {emp.full_name} ({emp.working_hours} giờ)")
                
            target_idx = input("Chọn số thứ tự nhân sự đối ứng (B): ").strip()
            
            try:
                target_emp = employees[int(target_idx)]
                
                if current_employee < target_emp:
                    comp_result = "ÍT HƠN nhân sự B."
                else:
                    comp_result = "KHÔNG ÍT HƠN nhân sự B."
                    
                total_hours = current_employee + target_emp
                
                print(f"\n[Kết quả So sánh]: Giờ công của nhân sự A {comp_result}")
                print(f"[Kết quả Tổng hợp]: Tổng số giờ làm việc của cả 2 là: {total_hours} giờ.")
                
                print("\n[Thử nghiệm bảo mật - Bẫy 3]: Thử cộng Nhân sự với một chuỗi ký tự chữ...")
                res = current_employee.__add__("Chuỗi chữ rác")
                if res == NotImplemented:
                    print("-> Trả về NotImplemented thành công! Chặn cộng sai kiểu dữ liệu.")
            except (ValueError, IndexError):
                print("Lựa chọn vị trí nhân sự không hợp lệ.")

        elif choice == "6":
            if not current_employee:
                print("[CẢNH BÁO] Không có đối tượng nhân sự giải ngân.")
                continue
                
            print("\n--- CHI TRẢ LƯƠNG QUA CỔNG ĐỐI TÁC TRUNG GIAN ---")
            print("1. Chi trả qua tài khoản Doanh nghiệp Vietcombank")
            print("2. Chi trả qua tài khoản Doanh nghiệp Techcombank")
            print("3. Thử nghiệm cổng lỗi (Kiểm tra Bẫy 4)")
            
            bank_choice = input("Chọn cổng ngân hàng (1-3): ").strip()
            
            if bank_choice == "1":
                service = VietcombankCorporateService()
            elif bank_choice == "2":
                service = TechcombankCorporateService()
            elif bank_choice == "3":
                class UnknownGateway:
                    def hack_code(self): pass
                service = UnknownGateway()
            else:
                continue
                
            try:
                salary_amount = current_employee.calculate_salary()
                execute_payroll(service, current_employee, salary_amount)
            except Exception as e:
                print(f"\n[LỖI BẪY DỮ LIỆU - BẪY 4]: {e}")

        elif choice == "7":
            print("\nCảm ơn đã sử dụng hệ thống Quản lý Nhân sự Rikkei Education Pro!")
            break

if __name__ == "__main__":
    main()