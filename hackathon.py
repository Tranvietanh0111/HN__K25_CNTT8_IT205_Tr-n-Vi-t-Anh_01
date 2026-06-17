worker=[]

def display_worker():
    if not worker:
        print("Danh sách sinh viên trống!")
        return
    print("\n--- DANH SÁCH SINH VIÊN ---")
    print("-" * 85)
    print(f"{'mã nv':<10} | {'họ tên':<20} | {'lương ngày':<10} | {'số công':<6} | {'phụ cấp':<10} | {'thu nhập':<10} | {'phân loại':<10}")
    print("-" * 85)
    for i in worker:
        print(f"{i['mã nv']:<10} | {i['họ tên']:<20} | {i['lương ngày']:<10} | {i['số công']:<7} | {i['phụ cấp']:<10} | {i['thu nhập']:<10} | {i['phân loại']:<10}")
    print("-" * 85)


def add_worker():
    print("\n--- THÊM NHÂN VIÊN MỚI ---")
    
    while True:
        nv_id = input("Nhập mã nhân viên: ").strip()
        if not nv_id:
            print("Lỗi: Mã nhân viên không được để trống!")
            continue
            
        is_duplicate = False
        for nv in worker:
            if nv["mã nv"] == nv_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("Mã nhân viên đã tồn tại")
            continue
        break
    
    while True:
        name = input("Nhập họ và tên: ").strip()
        if not name:
            print("Tên nhân viên không được để trống!")
            continue
        break

    while True:
        day_salary_input = input("Nhập lương ngày: ").strip()
        if day_salary_input.replace('.', '', 1).isdigit():
            day_salary= float(day_salary_input)
            if 0 <= day_salary:
                break
        print("Lỗi: Vui lòng nhập một số hợp lệ lơn hơn 0")

    while True:
        day_input = input("Nhập số công ").strip()
        if day_input.isdigit():
            day = int(day_input)
            if 0 <= day <= 31:
                break
        print("Lỗi: Vui lòng nhập một số hợp lệ từ 0 đến 31.")

    while True:
        help_input = input("Nhập phụ cấp: ").strip()
        if help_input.replace('.', '', 1).isdigit():
            help = float(help_input)
            if 0 <= help:
                break
        print("Lỗi: Vui lòng nhập một số lơn hơn 0.")
    

    salary = (day*day_salary)+help
    
    if salary < 9000000:
        rank = "Thấp"
    elif 9000000 <= salary < 15000000:
        rank = "Trung bình"
    elif 15000000 <= salary < 30000000:
        rank = "Khá"
    else:
        rank = "Cao"

    new_worker = {
        "mã nv": nv_id,
        "họ tên": name,
        "lương ngày": day_salary,
        "số công": day,
        "phụ cấp": help,
        "thu nhập": salary,
        "phân loại": rank
    }
    worker.append(new_worker)
    print("-> Thêm nhân viên thành công!")



def update_worker():
    print("\n--- CẬP NHẬT ĐIỂM SINH VIÊN ---")
    nv_id = input("Nhập mã nhân viên cần cập nhật: ").strip()
    
    found_index = -1
    for i in range(len(worker)):
        if worker[i]["mã nv"] == nv_id:
            found_index = i
            break
            
    if found_index == -1:
        print("Lỗi: Không tìm thấy nhân viên")
        return
    
    print(f"Đang cập nhật cho nhân viên: {worker[found_index]['họ tên']}")
    
    while True:
        day_salary_input = input("Nhập lương ngày mới: ").strip()
        if day_salary_input.replace('.', '', 1).isdigit():
            day_salary= float(day_salary_input)
            if 0 <= day_salary:
                break
        print("Lỗi: Vui lòng nhập một số hợp lệ lơn hơn 0")

    while True:
        day_input = input("Nhập số công mới ").strip()
        if day_input.isdigit():
            day = int(day_input)
            if 0 <= day <= 31:
                break
        print("Lỗi: Vui lòng nhập một số hợp lệ từ 0 đến 31.")

    while True:
        help_input = input("Nhập phụ cấp: ").strip()
        if help_input.replace('.', '', 1).isdigit():
            help = float(help_input)
            if 0 <= help:
                break
        print("Lỗi: Vui lòng nhập một số lơn hơn 0.")
    
    salary = (day*day_salary)+help
    
    if salary < 9000000:
        rank = "Thấp"
    elif 9000000 <= salary < 15000000:
        rank = "Trung bình"
    elif 15000000 <= salary < 30000000:
        rank = "Khá"
    else:
        rank = "Cao"
    
    worker[found_index]["lương ngày"] = day_salary
    worker[found_index]["số công"] = day
    worker[found_index]["phụ cấp"] = help
    worker[found_index]["thu nhập"] = salary
    worker[found_index]["phân loại"] = rank
    
    print("-> Cập nhật thành công!")


def delete_worker():
    print("\n--- XÓA nhân VIÊN ---")
    nv_id = input("Nhập mã nhân viên cần xóa: ").strip()
    
    found_index = -1
    for i in range(len(worker)):
        if worker[i]["mã nv"] == nv_id:
            found_index = i
            break
            
    if found_index == -1:
        print("Lỗi: Không tìm thấy mã nhân viên!")
        return
    
    confirm = input(f"Bạn có chắc muốn xóa nhân viên '{worker[found_index]['họ tên']}' không? (y/n): ").strip().lower()
    if confirm == 'y':
        del worker[found_index]
        print("-> Đã xóa nhân viên thành công!")
    else:
        print("-> Đã hủy thao tác xóa.")


def search_worker():
    print("\n--- TÌM KIẾM nhân VIÊN ---")
    keyword = input("Nhập mã hoặc tên nhân viên cần tìm: ").strip().lower()
    
    results = []
    for nv in worker:
        if keyword == nv["mã nv"].lower() or keyword in nv["họ tên"].lower():
            results.append(nv)
            
    if results:
        print("\nKết quả tìm kiếm:")
        print("-" * 85)
        print(f"{'mã nv':<10} | {'họ tên':<20} | {'lương ngày':<10} | {'số công':<6} | {'phụ cấp':<10} | {'thu nhập':<10} | {'phân loại':<10}")
        print("-" * 85)
        for i in results:
            print(f"{i['mã nv']:<10} | {i['họ tên']:<20} | {i['lương ngày']:<10} | {i['số công']:<7} | {i['phụ cấp']:<10} | {i['thu nhập']:<10} | {i['phân loại']:<10}")
        print("-" * 85)
    else:
        print("-> Không tìm thấy nhân viên phù hợp!")




def show_salary():
    print("\n--- THỐNG KÊ QUỸ LƯƠNG VÀ NHÂN SỰ ---")
    if not worker:
        print("Danh sách nhân viên trống, không có dữ liệu để thống kê.")
        return

    stats = {"Cao": 0, "Khá": 0, "Trung bình": 0, "Thấp": 0}
    
    for nv in worker:
        stats[nv["phân loại"]] += 1
        
    print("-" * 30)
    print(f"{'phân loại':<15} | {'Số lượng':<10}")
    print("-" * 30)
    for rank, count in stats.items():
        print(f"{rank:<15} | {count:<10}")
    print("-" * 30)

def ranking():
    print("\n--- PHÂN LOẠI THU NHẬP TOÀN BỘ NHÂN VIÊN ---")
    if not worker:
        print("Danh sách nhân viên trống!")
        return
        
    for nv in worker:
        salary = (nv["số công"]*nv["lương ngày"])+nv["phụ cấp"]
        
        if salary < 9000000:
            rank = "Thấp"
        elif 9000000 <= salary < 15000000:
            rank = "Trung bình"
        elif 15000000 <= salary < 30000000:
            rank = "Khá"
        else:
            rank = "Cao"
            
        nv["thu nhập"] = salary
        nv["phân loại"] = rank
        
    print("-> Đã rà soát và phân loại lại thu nhập cho toàn bộ nhân viên thành công!")
    
    print("-" * 85)
    print(f"{'mã nv':<10} | {'họ tên':<20} | {'lương ngày':<10} | {'số công':<6} | {'phụ cấp':<10} | {'thu nhập':<10} | {'phân loại':<10}")
    print("-" * 85)
    for i in worker:
        print(f"{i['mã nv']:<10} | {i['họ tên']:<20} | {i['lương ngày']:<10} | {i['số công']:<7} | {i['phụ cấp']:<10} | {i['thu nhập']:<10} | {i['phân loại']:<10}")
    print("-" * 85)





while True:
    print(f"""
1.Hiển thị danh sách nhân viên
2.Tiếp nhận nhân viên mới 
3.Cập nhật thông tin và ngày công 
4.Xóa nhân viên
5.Tìm kiếm nhân viên
6.Thống kê quỹ lương và nhân sự
7.Phân loại thu nhập tự động
8.Thoát chương trình
""")
    choice = input("vui lòng nhập lựa chọn: ").strip()
    if choice=='1':
        display_worker()
    elif choice=='2':
        add_worker()
    elif choice=='3':
        update_worker()
    elif choice=='4':
        delete_worker()
    elif choice=='5':
        search_worker()
    elif choice=='6':
        show_salary()
    elif choice=='7':
        ranking()
    elif choice=='8':
        print("Thoát thành công")
        break
    else:
        print("Vui lòng nhập lại")    
    