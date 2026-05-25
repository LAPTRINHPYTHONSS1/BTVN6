# --- KHỐI KHỞI TẠO ---
print("=== KIOSK TIẾP NHẬN & KHAI BÁO Y TẾ - SỨC KHỎE VÀNG ===")

# --- KHỐI THU THẬP DỮ LIỆU ---
# Thiết kế prompt chi tiết để tránh lỗi nhập liệu
patient_name = input("Nhập họ và tên của bạn: ")
patient_id = input("Nhập mã bệnh nhân (VD: BN12345): ")
raw_temp = input("Nhập nhiệt độ cơ thể (VD: 37.5): ")
raw_heart = input("Nhập nhịp tim (VD: 75): ")
raw_weight = input("Nhập cân nặng (VD: 60.5): ")

# --- KHỐI XỬ LÝ ÉP KIỂU ---
body_temperature = float(raw_temp)
heart_rate = int(raw_heart)
weight = float(raw_weight)

# --- KHỐI HIỂN THỊ ---
# 1. Phiếu khám bệnh
print("\n" + "="*45)
print("          PHIẾU KHÁM BỆNH ĐIỆN TỬ")
print("="*45)
print(f"Họ tên: {patient_name}")
print(f"Mã BN : {patient_id}")
print(f"Sinh hiệu: {body_temperature}°C | {heart_rate} BPM | {weight} kg")
print("="*45)

# 2. Log hệ thống (Dành cho IT kiểm tra kiểu dữ liệu)
print("\n[LOG HỆ THỐNG - DỮ LIỆU ĐÃ CHUẨN HÓA]")
print(f"patient_name: {type(patient_name)}")
print(f"patient_id: {type(patient_id)}")
print(f"body_temperature: {type(body_temperature)}")
print(f"heart_rate: {type(heart_rate)}")
print(f"weight: {type(weight)}")