import random
from collections import defaultdict

# ========== THIẾT LẬP DỮ LIỆU CÔNG TY ==========

class NhanVien:
    """Lớp đại diện cho một nhân viên trong công ty"""
    def __init__(self, id_nhan_vien, ho_ten, phong_ban):
        self.id = id_nhan_vien
        self.ho_ten = ho_ten
        self.phong_ban = phong_ban
        # Danh sách những người mà nhân viên này có liên hệ/biết đến
        self.danh_sach_lien_he = []
    
    def them_lien_he(self, id_nguoi_khac):
        """Thêm một người vào danh sách liên hệ"""
        if id_nguoi_khac not in self.danh_sach_lien_he:
            self.danh_sach_lien_he.append(id_nguoi_khac)
    
    def get_so_lien_he(self):
        """Trả về số lượng người mà nhân viên này biết"""
        return len(self.danh_sach_lien_he)


class CongTy:
    """Lớp đại diện cho công ty với 300 nhân viên"""
    def __init__(self, so_nhan_vien=300):
        self.so_nhan_vien = so_nhan_vien
        self.danh_sach_nhan_vien = {}
        self.tao_nhan_vien()
        self.tao_mang_lien_he()
    
    def tao_nhan_vien(self):
        """Tạo danh sách 300 nhân viên với tên và phòng ban"""
        # Danh sách phòng ban trong công ty
        cac_phong_ban = ["Kinh Doanh", "Kỹ Thuật", "Nhân Sự", "Marketing", "Kế Toán", "Hành Chính"]
        
        for i in range(self.so_nhan_vien):
            id_nv = i + 1
            ho_ten = f"Nhân viên {id_nv}"
            phong_ban = random.choice(cac_phong_ban)
            
            self.danh_sach_nhan_vien[id_nv] = NhanVien(id_nv, ho_ten, phong_ban)
    
    def tao_mang_lien_he(self):
        """
        Tạo mạng lưới liên hệ giữa các nhân viên
        Mô phỏng tình huống thực tế:
        - Mọi người trong cùng phòng đều biết nhau
        - Mỗi người có một vài liên hệ với những phòng ban khác
        """
        # Bước 1: Tạo liên hệ trong cùng phòng ban
        phong_ban_theo_nhan_vien = defaultdict(list)
        for id_nv, nhan_vien in self.danh_sach_nhan_vien.items():
            phong_ban_theo_nhan_vien[nhan_vien.phong_ban].append(id_nv)
        
        # Mọi người trong cùng phòng đều biết nhau
        for phong_ban, danh_sach_id in phong_ban_theo_nhan_vien.items():
            for id_nv in danh_sach_id:
                for id_khac in danh_sach_id:
                    if id_nv != id_khac:
                        self.danh_sach_nhan_vien[id_nv].them_lien_he(id_khac)
        
        # Bước 2: Tạo liên hệ ngẫu nhiên giữa các phòng ban khác nhau
        # Mỗi nhân viên có 5-15 liên hệ với những phòng ban khác
        for id_nv in self.danh_sach_nhan_vien:
            so_lien_he_them = random.randint(5, 15)
            for _ in range(so_lien_he_them):
                id_khac = random.randint(1, self.so_nhan_vien)
                if id_nv != id_khac:
                    self.danh_sach_nhan_vien[id_nv].them_lien_he(id_khac)
    
    def tim_nguoi_noi_tieng_nhat(self):
        """
        Tìm người nổi tiếng nhất trong công ty
        Người nổi tiếng = người được biết đến bởi nhiều người khác nhất
        """
        # Đếm số lần mỗi người được nhắc đến trong danh sách liên hệ của người khác
        so_lan_duoc_biet_den = defaultdict(int)
        
        for id_nv, nhan_vien in self.danh_sach_nhan_vien.items():
            for id_lien_he in nhan_vien.danh_sach_lien_he:
                so_lan_duoc_biet_den[id_lien_he] += 1
        
        # Tìm người có số lần được biết đến nhiều nhất
        id_nguoi_noi_tieng = max(so_lan_duoc_biet_den, key=so_lan_duoc_biet_den.get)
        
        return id_nguoi_noi_tieng, so_lan_duoc_biet_den[id_nguoi_noi_tieng]
    
    def hien_thi_ket_qua(self):
        """Hiển thị kết quả: người nổi tiếng nhất"""
        id_nguoi_noi_tieng, so_lan_duoc_biet = self.tim_nguoi_noi_tieng_nhat()
        nhan_vien = self.danh_sach_nhan_vien[id_nguoi_noi_tieng]
        
        print("=" * 60)
        print("CÔNG TY CÓ 300 NHÂN VIÊN")
        print("=" * 60)
        print(f"\n NGƯỜI NỔI TIẾNG NHẤT:")
        print(f"   Tên: {nhan_vien.ho_ten}")
        print(f"   ID: {nhan_vien.id}")
        print(f"   Phòng ban: {nhan_vien.phong_ban}")
        print(f"   Số người biết đến: {so_lan_duoc_biet} / {self.so_nhan_vien}")
        print(f"   Tỉ lệ nổi tiếng: {(so_lan_duoc_biet / self.so_nhan_vien * 100):.1f}%")
        print("\n" + "=" * 60)
        print(f"   Tổng liên hệ cá nhân: {nhan_vien.get_so_lien_he()} người")
        print("=" * 60)


# ========== CHƯƠNG TRÌNH CHÍNH ==========

def main():
    # Tạo công ty với 300 nhân viên
    cong_ty = CongTy(so_nhan_vien=300)
    
    # Hiển thị kết quả: tìm người nổi tiếng nhất
    cong_ty.hien_thi_ket_qua()


if __name__ == "__main__":
    main()
