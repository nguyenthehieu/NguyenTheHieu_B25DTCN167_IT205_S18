list_soccer = [
    {
        'id': 'CT007',
        'name': 'Nguyen Quang Hai',
        'matches': 10,
        'goals': 5,
        'kien_tao': 4,
        'hieu_suat': 33,
        'rank': 'Trụ cột đội bóng'
    },
    {
        'id': 'CT001',
        'name': 'Nguyen Cong Phuong',
        'matches': 35,
        'goals': 20,
        'kien_tao': 11,
        'hieu_suat': 117,
        'rank': 'Ngôi sao đẳng cấp'
    }
]

def display_soccer(soccers):
    if len(soccers) == 0:
        print('Danh sách cầu thủ rỗng')
    else:
        print(f"{'Mã CT':<6} | {'Họ và tên':<20} | {'Số trận':<10} | {'Bàn thắng':<10} | {'Số kiến tạo':<10} | {'Điểm hiệu suất':<10} | {'Phân loại':<20}")
        print('-'*100)

        for soccer in soccers:
            print(f"{soccer['id']:<6} | {soccer['name']:<20} | {soccer['matches']:<10} | {soccer['goals']:<10} | {soccer['kien_tao']:<10} | {soccer['hieu_suat']:<10} | {soccer['rank']:<20}")


def add_soccer(soccers):
    new_soccer = {}

    while True:
        new_soccer['id'] = input("Nhập mã CT: ").strip().upper()

        if not new_soccer['id']:
            print("Mã CT không được để trống")
            continue

        flag = False
        for i in soccers:
            if new_soccer['id'] == i['id']:
                flag = True
                break
            
        if flag:
            print('Mã CT đã tồn tại')
        else:
            break

    while True:
        new_soccer['name'] = input("Nhập tên CT: ").strip().title()

        if not new_soccer['name']:
            print("Tên CT không được để trống")
            continue
        
        break
    
    while True:
        try:
            new_soccer['matches'] = int(input("Nhập số trận thi đấu: ").strip())
        except ValueError:
            print("Số trận thi đấu là số nguyên.")

        if new_soccer['matches'] < 0 or new_soccer['matches'] > 50:
            print("Số trận thi đấu nằm trong khoảng 0 đến 50")
        else:
            break

    while True:
        try:
            new_soccer['goals'] = int(input("Nhập số bàn thắng: ").strip())
            new_soccer['kien_tao'] = int(input("Nhập số bàn kiến tạo: ").strip())
        except ValueError:
            print("Số bàn thắng và Số kiến tạo là số nguyên.")

        if new_soccer['goals'] < 0 and new_soccer['kien_tao']:
            print("Số bàn thắng và Số kiến tạo phải lớn hơn hoặc bằng 0")
        else:
            break

    new_soccer['hieu_suat'] = new_soccer['matches'] + (new_soccer['goals'] * 3) + (new_soccer['kien_tao'] * 2)
    if new_soccer['hieu_suat'] >= 50:
        new_soccer['rank'] = 'Ngôi sao đẳng cấp'
    elif 30 <= new_soccer['hieu_suat'] < 50:
        new_soccer['rank'] = 'Trụ cột đội bóng'
    elif 15 <= new_soccer['hieu_suat'] < 30:
        new_soccer['rank'] = 'Dự bị chiến lược'
    else: 
        new_soccer['rank'] = 'Cần thanh lý / Cho mượn'

    soccers.append(new_soccer)
    print(f"Đã thêm cầu thủ {new_soccer['name']} thành công.")

def update_soccer(soccers):
    while True:
        id_search = input("Nhập mã CT cần cập nhật: ").strip().upper()
        flag = False

        for s in soccers:
            if id_search == s['id']:
                flag = True

                while True:
                    try:
                        s['matches'] = int(input("Nhập số trận thi đấu: ").strip())
                    except ValueError:
                        print("Số trận thi đấu là số nguyên.")

                    if new_soccer['matches'] < 0 or new_soccer['matches'] > 50:
                        print("Số trận thi đấu nằm trong khoảng 0 đến 50")
                    else:
                        break

                while True:
                    try:
                        s['goals'] = int(input("Nhập số bàn thắng: ").strip())
                        s['kien_tao'] = int(input("Nhập số bàn kiến tạo: ").strip())
                    except ValueError:
                        print("Số bàn thắng và Số kiến tạo là số nguyên.")

                    if s['goals'] < 0 and s['kien_tao']:
                        print("Số bàn thắng và Số kiến tạo phải lớn hơn hoặc bằng 0")
                    else:
                        break

                s['hieu_suat'] = s['matches'] + (s['goals'] * 3) + (s['kien_tao'] * 2)
                if s['hieu_suat'] >= 50:
                    s['rank'] = 'Ngôi sao đẳng cấp'
                elif 30 <= s['hieu_suat'] < 50:
                    s['rank'] = 'Trụ cột đội bóng'
                elif 15 <= s['hieu_suat'] < 30:
                    s['rank'] = 'Dự bị chiến lược'
                else: 
                    s['rank'] = 'Cần thanh lý / Cho mượn'

                print("Cập nhật thành công")
                return
        
        print('Không tìm thấy mã CT')

def delete_soccer(soccers):
    while True:
        id_search = input("Nhập mã CT cần cập nhật: ").strip().upper()
        flag = False

        for s in soccers:
            if id_search == s['id']:
                flag = True
                while True:
                    answer = input("Bạn có chắc muốn xóa cầu thủ này khỏi danh sách không? (Y/N): ").strip().upper()

                    if answer == 'Y':
                        soccers.remove(s)
                        print("Đã xóa thành công")
                        return
                    
                    elif answer == 'N':
                        print("Đã hủy xóa")
                        return
                    
                    else:
                        print("Lựa chọn không hợp lệ.")
                
        print("Không tìm thấy mã CT.")

def search_soccer(soccers):
    while True:
        print("""
    === TÌM KIẾM CẦU THỦ === 
    1. Tìm theo Mã CT
    2. Tìm theo Họ tên CT
""")
        choose = int(input("Chọn 1 hoặc 2: "))

        if choose == 1:
            result = []
            id_search = input("Nhập mã CT cần tìm: ").strip().upper()

            for s in soccers:
                if id_search == s['id']:
                    result.append(s)
                
            if len(result) > 0:
                print("=== Kết quả tìm kiếm ===")
                display_soccer(result)
                break
            else:
                print("Không tìm thấy Cầu thủ")
        
        if choose == 2:
            name_search = input("Nhập tên CT cần tìm: ").strip().lower()

            result = []

            for s in soccers:
                if name_search in s['name'].lower():
                    result.append(s)

            if len(result) > 0:
                print("=== Kết quả tìm kiếm ===")
                display_soccer(result)
                break
            else:
                print("Không tìm thấy Cầu thủ.")

        else:
            print("Lựa chọn không hợp lệ.")

def statistical_score(soccers):
    star = 0
    tru_cot = 0
    du_bi = 0
    thanh_ly = 0

    for i in soccers:
    if i['rank'] == 'Ngôi sao đẳng cấp':
        star += 1
    elif i['rank'] == 'Trụ cột đội bóng':
        tru_cot += 1
    elif i['rank'] == 'Dự bị chiến lược':
        du_bi += 1
    else:
        thanh_ly += 1
    print("=== THỐNG KÊ ===")
    print(f"Ngôi sao đẳng cấp: {star}")
    print(f"Trụ cột đội bóng: {tru_cot}")
    print(f"Dự bị chiến lược: {du_bi}")
    print(f"Cần thanh lý / Cho mượn: {thanh_ly}")
    

while True:
    print("""
=== QUẢN LÝ CẦU THỦ ===
1. Hiển thị danh sách cầu thủ
2. Tiếp nhận cầu thủ mới
3. Cập nhật thông tin và chỉ số
4. Xóa cầu thủ (Thanh lý hợp đông)
5. Tìm kiếm cầu thủ
6. Thống kê phân loại phong độ
7. Thoát chương trình
""")
    
    choice = int(input("Chọn chức năng (1-7): "))

    match choice:
        case 1:
            display_soccer(list_soccer)

        case 2:
            add_soccer(list_soccer)

        case 3:
            update_soccer(list_soccer)

        case 4:
            delete_soccer(list_soccer)

        case 5:
            search_soccer(list_soccer)

        case 6:
            statistical_score(list_soccer)
        
        case 7:
            print("Đã thoát chương trình.")
            break
        
        case _:
            print("Lựa chọn không hợp lệ !!!")