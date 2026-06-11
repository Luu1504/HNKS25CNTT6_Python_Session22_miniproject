import logging
import unittest

# ---------------------------------------------------------
# PHẦN I & II: CẤU HÌNH, NGHIỆP VỤ VÀ GIAO DIỆN
# ---------------------------------------------------------

# Cấu hình hệ thống Logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def show_devices(devices):
    """Hiển thị danh sách thiết bị dưới dạng bảng"""
    if not devices:
        print("\n--- [Hệ thống trống, không có thiết bị nào] ---")
        return
    
    print("\n" + "="*85)
    print(f"{'Mã TB':<10} | {'Vị trí xưởng':<20} | {'CS Cũ':<10} | {'CS Mới':<10} | {'Trạng thái':<15}")
    print("-" * 85)
    for d in devices:
        print(f"{d['id']:<10} | {d['location']:<20} | {d['old_index']:<10} | {d['new_index']:<10} | {d['status']:<15}")
    print("="*85 + "\n")

def update_indices(devices):
    """Cập nhật chỉ số điện năng tiêu thụ"""
    d_id = input("Nhập mã thiết bị cần cập nhật: ").strip()
    
    # Tìm kiếm thiết bị
    device = next((d for d in devices if d['id'] == d_id), None)
    if not device:
        print("\n[ERR-E01]: Không tìm thấy mã thiết bị trong hệ thống!\n")
        return

    # Vòng lặp bắt lỗi và validate dữ liệu nhập
    while True:
        try:
            old_idx = int(input("Nhập chỉ số cũ: "))
            new_idx = int(input("Nhập chỉ số mới: "))

            if old_idx < 0 or new_idx < 0:
                print("Lỗi: Chỉ số phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
                continue
            if new_idx < old_idx:
                print("\n[ERR-E02]: Chỉ số mới không được nhỏ hơn chỉ số cũ. Vui lòng nhập lại!\n")
                continue

            # Ghi đè dữ liệu
            device['old_index'] = old_idx
            device['new_index'] = new_idx
            print(f"\n=> Đã cập nhật thành công chỉ số cho thiết bị {d_id}!\n")
            break
        except ValueError:
            print("Lỗi: Dữ liệu nhập vào phải là số nguyên (Integer). Vui lòng nhập lại!")

def activate_warning(devices):
    """Kiểm tra và kích hoạt cảnh báo quá tải"""
    d_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ").strip()
    
    device = next((d for d in devices if d['id'] == d_id), None)
    if not device:
        print("\n[ERR-E01]: Không tìm thấy mã thiết bị trong hệ thống!\n")
        return

    if device['status'] == 'Overload':
        print("\n[ERR-E04]: Thiết bị đã ở trạng thái Overload từ trước!\n")
        return

    consumption = device['new_index'] - device['old_index']
    if consumption > 5000:
        device['status'] = 'Overload'
        # Log mức WARNING theo yêu cầu
        logging.warning(f"Thiết bị {d_id} tiêu thụ {consumption} kWh (> 5000 kWh). Đã chuyển sang Overload!")
    else:
        print(f"\n=> Thiết bị {d_id} an toàn (Tiêu thụ: {consumption} kWh).\n")

def calculate_energy_financials(devices):
    """
    Tính toán tài chính.
    Chỉ xử lý logic, trả về Tuple (tổng_điện, phần_trăm_chiết_khấu, tổng_tiền_sau_chiết_khấu)
    """
    total_consumption = sum(d['new_index'] - d['old_index'] for d in devices)
    base_price = 3000
    discount_percent = 0

    # Áp dụng chiết khấu nếu đạt mốc
    if total_consumption >= 50000:
        discount_percent = 3

    total_cost = total_consumption * base_price
    total_cost_after_discount = total_cost * (1 - discount_percent / 100)

    return (total_consumption, discount_percent, total_cost_after_discount)

def main():
    """Hàm điều phối chính chứa dữ liệu gốc và vòng lặp Menu"""
    # Dữ liệu gốc khởi tạo dạng List of Dictionaries
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("=== MENU HỆ THỐNG GIÁM SÁT NĂNG LƯỢNG ===")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện (Check-in)")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí")
        print("5. Thoát chương trình")
        
        try:
            choice = int(input("Vui lòng chọn chức năng (1-5): "))
            
            if choice == 1:
                show_devices(devices)
            elif choice == 2:
                update_indices(devices)
            elif choice == 3:
                activate_warning(devices)
            elif choice == 4:
                # Nơi gọi hàm tiếp nhận Tuple và in ra màn hình
                total_kwh, discount, total_vnd = calculate_energy_financials(devices)
                print("\n--- BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ---")
                print(f"Tổng điện tiêu thụ : {total_kwh:,.0f} kWh")
                print(f"Chiết khấu áp dụng  : {discount}%")
                print(f"Tổng tiền thanh toán: {total_vnd:,.0f} VND")
                print("-" * 34 + "\n")
            elif choice == 5:
                print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
                break
            else:
                print("\nLỗi: Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5!\n")
        
        except ValueError:
            print("\nLỗi: Bạn phải nhập vào một số nguyên (1-5). Không nhập ký tự chữ!\n")

# ---------------------------------------------------------
# PHẦN III: UNIT TEST (GỘP CHUNG VÀO FILE)
# ---------------------------------------------------------
class TestEnergyFinancials(unittest.TestCase):

    def test_below_discount_threshold(self):
        """Case 1: Tổng tiêu thụ < 50,000 kWh (0% discount)"""
        devices = [{'id': 'T01', 'location': 'Zone 1', 'old_index': 0, 'new_index': 10000, 'status': 'Normal'}]
        result = calculate_energy_financials(devices)
        self.assertEqual(result, (10000, 0, 30000000.0))

    def test_exact_discount_threshold(self):
        """Case 2: Tổng tiêu thụ = 50,000 kWh (3% discount)"""
        devices = [{'id': 'T02', 'location': 'Zone 2', 'old_index': 0, 'new_index': 50000, 'status': 'Normal'}]
        result = calculate_energy_financials(devices)
        self.assertEqual(result, (50000, 3, 145500000.0))

    def test_above_discount_threshold(self):
        """Case 3: Tổng tiêu thụ > 50,000 kWh (3% discount)"""
        devices = [{'id': 'T03', 'location': 'Zone 3', 'old_index': 1000, 'new_index': 61000, 'status': 'Normal'}]
        result = calculate_energy_financials(devices)
        self.assertEqual(result, (60000, 3, 174600000.0))

# ---------------------------------------------------------
# CHẠY CHƯƠNG TRÌNH
# ---------------------------------------------------------
if __name__ == "__main__":
    # Để chạy Unit Test tích hợp, bạn có thể chạy lệnh trong Terminal: 
    # python -m unittest main.py
    
    # Khởi chạy giao diện chính của ứng dụng
    main()