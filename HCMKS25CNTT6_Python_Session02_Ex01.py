'''
Phân tích lỗi:
    Trace code:
    Chương trình kiểm tra từ trên xuống:
        - if heart_rate > 100: -> điều kiện thỏa mãn (135 > 100).
        -> in ra "YELLOW"
        - Cách khối lệnh điều kiện phía sau bị bỏ qua.
    Khái niệm "luồng thực thi từ trên xuống dưới" trong if-elif-else:
        - Python sẽ kiểm tra lần lượt từng điều kiện từ trên xuống.
        - Khi gặp điều kiện đúng đầu tiên, nó thực thi khối lệnh đó và bỏ qua toàn bộ các điều kiện phía sau.
        - Vì vậy, thứ tự sắp xếp điều kiện rất quan trọng. 
    Nguyên nhân khối lệnh "RED" bị bỏ qua:
        - Do khối lệnh "YELLOW" (heart_rate > 100) được đặt trước 
        nên với giá trị 135 -> thỏa mãn điều kiện -> dừng chương trình tại YELLOW
        -> Kết quả: bệnh nhân nguy kịch (RED) lại bị phân loại sai thành YELLOW.
'''

# Sửa code
print("---- EMERGENCY TRIAGE SYSTEM ----")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")
