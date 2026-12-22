import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# CẤU HÌNH TRANG WEB
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# 1. TẠO DỮ LIỆU
data = {
    "Ho_ten": [
        "An", "Binh", "Chi", "Dung", "Ha",
        "Lan", "Minh", "Nam", "Phuc", "Trang"
    ],
    "Chuyen_can": [8, 9, 7, 8, 9, 7, 8, 8, 9, 10],
    "Giua_ky": [7, 8, 6, 9, 8, 7, 9, 8, 8, 9],
    "Cuoi_ky": [8, 7, 8, 9, 7, 6, 8, 7, 9, 8]
}

df = pd.DataFrame(data)

# 2. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
)

# 3. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7:
        return "Khá"
    elif diem >= 5:
        return "Trung bình"
    else:
        return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 4. TIÊU ĐỀ
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý điểm và xếp loại sinh viên")

# 5. HIỂN THỊ BẢNG ĐIỂM
st.subheader("Bảng điểm 10 sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(bang_diem, use_container_width=True)

# 6. THỐNG KÊ ĐIỂM
st.subheader("Thống kê kết quả học tập")

diem_tb = df["Tong_ket"].mean()
cao_nhat = df.loc[df["Tong_ket"].idxmax()]
thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sinh_vien_dat = (df["Tong_ket"] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", round(cao_nhat["Tong_ket"], 2))
col3.metric("Điểm thấp nhất", round(thap_nhat["Tong_ket"], 2))
col4.metric("Số sinh viên đạt", int(so_sinh_vien_dat))

st.write("**Sinh viên có điểm cao nhất:**",
         cao_nhat["Ho_ten"])
st.write("**Sinh viên có điểm thấp nhất:**",
         thap_nhat["Ho_ten"])

# 7. CHỌN SINH VIÊN
st.subheader("Tra cứu điểm sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Ho_ten"]
)

sv = df[df["Ho_ten"] == ten_sv].iloc[0]

st.write("**Họ tên:**", sv["Ho_ten"])
st.write("**Điểm chuyên cần:**", sv["Chuyen_can"])
st.write("**Điểm giữa kỳ:**", sv["Giua_ky"])
st.write("**Điểm cuối kỳ:**", sv["Cuoi_ky"])
st.write("**Điểm tổng kết:**", round(sv["Tong_ket"], 2))
st.write("**Xếp loại:**", sv["Xep_loai"])

# 8. VẼ BIỂU ĐỒ
st.subheader("Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.barh(df["Ho_ten"], df["Tong_ket"])

ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.5)

plt.tight_layout()

st.pyplot(fig)
plt.close(fig)

# 9. THÔNG TIN NGƯỜI TẠO
st.markdown("---")
st.caption("Người tạo: Nguyễn Ngọc Yến Nhi")
st.caption("MSSV: 082308011849")
