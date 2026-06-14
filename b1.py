# Nguyên nhân: Lỗi này xảy ra khi chương trình thực hiện phép tính KDA cho tuyển thủ ShowMaker.
# Chi tiết: Trong dữ liệu API trả về, số lần bị hạ gục (Deaths) của ShowMaker bằng "0". Khi chạy đến dòng code kda = (int(k) + int(a)) / int(d), hệ thống ép kiểu "0" thành số nguyên 0 và dùng nó làm mẫu số. Trong toán học và trong Python, việc chia một số cho 0 là không hợp lệ, dẫn đến việc Python tung ra ngoại lệ (Exception) ZeroDivisionError và làm sập ứng dụng ngay lập tức.

# Tên lỗi (Exception): ValueError.
# Nguyên nhân: Dữ liệu số lần bị hạ gục của Chovy đang bị lỗi cấu trúc từ API, trả về một chuỗi chữ là "ba" thay vì ký tự số "3". Khi chương trình chạy đến lệnh int(d) (tương đương int("ba")), Python không thể chuyển đổi một chuỗi ký tự chữ thuần túy sang số nguyên hệ thập phân được, do đó hàm int() sẽ ném ra lỗi ValueError: invalid literal for int() with base 10: 'ba'.

# Đánh giá: Cách đặt tên biến hiện tại (ds, x, n, k, d, a) vi phạm nghiêm trọng nguyên tắc Clean Code. Đây là kiểu đặt tên viết tắt, tối nghĩa, ép người đọc phải tự "dịch" code. Khi dự án lớn lên, việc này sẽ tạo ra một "bức vách" gây mất thời gian bảo trì và dễ sinh lỗi.Đề xuất thay đổi (Self-documenting code):ds $\rightarrow$ player_data_list hoặc tournament_statsx $\rightarrow$ player_record hoặc playern $\rightarrow$ player_name hoặc namek $\rightarrow$ killsd $\rightarrow$ deathsa $\rightarrow$ assists

# Tính tái sử dụng (Reusability): Bạn không cần viết lại công thức tính KDA ở những nơi khác (ví dụ: trang hiển thị profile tuyển thủ, bảng tổng sắp giải đấu, hay module tính MVP).
# Dễ bảo trì (Maintainability): Nếu ban tổ chức thay đổi luật chơi (ví dụ: mạng hỗ trợ chỉ tính bằng 0.5 mạng hạ gục), bạn chỉ cần sửa đúng một nơi duy nhất bên trong hàm calculate_kda thay vì đi lùng sục khắp toàn bộ source code.
# Code sạch và rõ ràng: Hàm chính chỉ làm nhiệm vụ duyệt danh sách và hiển thị, không bị ôm đồm logic tính toán toán học (áp dụng đúng nguyên tắc Đơn nhiệm - Single Responsibility Principle).

tournament_stats = [
    ("Faker", "10", "2", "8"),     
    ("ShowMaker", "15", "0", "10"), 
    ("Chovy", "12", "ba", "5"),     
    ("Knight", "6", "1", "12")       
]

def calculate_kda(kills: int, deaths: int, assists: int) -> float:
    """
    Tính toán chỉ số KDA dựa trên số mạng hạ gục, bị hạ gục và hỗ trợ.
    Ném ra ZeroDivisionError nếu deaths = 0 để hàm xử lý chính bẫy lỗi.
    """
    if deaths == 0:
        raise ZeroDivisionError
    return (kills + assists) / deaths

def process_tournament_kda(player_data_list):
    """
    Duyệt qua danh sách tuyển thủ, xử lý ép kiểu, tính toán và in kết quả.
    Đảm bảo bẫy lỗi an toàn để không làm sập hệ thống.
    """
    print("--- BẢNG XẾP HẠNG KDA ---")
    
    for player_record in player_data_list:
        player_name = player_record[0]
        
        try:
            kills = int(player_record[1])
            deaths = int(player_record[2])
            assists = int(player_record[3])
            
            kda_score = calculate_kda(kills, deaths, assists)
            print(f"Tuyển thủ {player_name} có chỉ số KDA là: {kda_score:.1f}")
            
        except ZeroDivisionError:
            print(f"[{player_name}]: KDA Hoàn hảo (Perfect Game)!")
            continue
            
        except ValueError:
            print(f"[{player_name}]: Lỗi dữ liệu không hợp lệ!")
            continue

if __name__ == "__main__":
    process_tournament_kda(tournament_stats)










