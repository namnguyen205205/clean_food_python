# các kiểu dữ liệu: int, str, float, bool
# cách biểu diễn kiểu dữ liệu: ten_bien: kieu_du_lieu = gia_tri
# cách biêu diễn hàm: def Ten_ham(tham_so: kiêu_du_lieu) ->Kieu_tra_về:
# 1: số nguyên
tuoi: int = 5
so_luong_ton_kho = 100
def tang_so_luong(so_luong: int, them_vao: int) -> int:
    return so_luong + them_vao
ket_qua: int = tang_so_luong(100,50)
print(ket_qua)
print(tuoi)
print(so_luong_ton_kho)

# 2: chuỗi kí tự (str)
ten_san_pham: str = "rau cải xanh"
ma_san_pham: str = "sp0001"
def tao_mo_ta(ten:str, ma: str)-> str:
    return f"[{ma}-{ten}]"
mo_ta:str = tao_mo_ta("rau cải xanh", "sp0001")
print(mo_ta)