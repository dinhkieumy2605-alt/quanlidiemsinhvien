# ============================================================
# PROJECT: QUẢN LÝ ĐIỂM SINH VIÊN VÀ TẠO WEB APP
# Cài thư viện: pip install pandas matplotlib streamlit
# Chạy web app: streamlit run app.py
# ============================================================

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# #1. TẠO DATAFRAME
# Dữ liệu minh họa gồm 10 sinh viên. Có thể thay bằng dữ liệu lớp thực tế.
data = {
    "Ho_ten": [
        "Nguyễn Minh An", "Trần Thanh Bình", "Nguyễn Quốc Cường",
        "Phạm Hoàng Dũng", "Đặng Thu Hà", "Trịnh Mỹ Nhân",
        "Bùi Gia Linh", "Nguyễn Thành Nam", "Trần Hoàng Phúc",
        "Nguyễn Ngọc Tiên"
    ],
    "Chuyen_can": [9.0, 8.5, 7.5, 9.5, 8.0, 7.0, 9.0, 8.0, 8.5, 10.0],
    "Giua_ky":    [8.5, 7.5, 8.0, 9.0, 7.0, 6.5, 8.5, 7.5, 8.0, 9.0],
    "Cuoi_ky":    [9.0, 8.0, 7.0, 9.5, 8.0, 6.0, 8.5, 7.0, 8.5, 9.5]
}

df = pd.DataFrame(data)

# #2. TÍNH ĐIỂM TỔNG KẾT
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# #3. XẾP LOẠI SINH VIÊN
def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    elif diem >= 7.0:
        return "Khá"
    elif diem >= 5.0:
        return "Trung bình"
    return "Yếu"

df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# #4. THỐNG KÊ
diem_trung_binh = df["Tong_ket"].mean()
sv_cao_nhat = df.loc[df["Tong_ket"].idxmax()]
sv_thap_nhat = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = int((df["Tong_ket"] >= 5).sum())

# #5. TRỰC QUAN HÓA BẰNG MATPLOTLIB
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"], color="cornflowerblue")
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ và tên")
ax.set_xlim(0, 10)
ax.grid(axis="x", linestyle="--", alpha=0.35)
fig.tight_layout()

# #6. TẠO WEB APP BẰNG STREAMLIT
st.set_page_config(page_title="Quản lý điểm sinh viên", page_icon="📚", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Bảng điểm, kết quả xếp loại và thống kê điểm tổng kết của lớp.")

st.subheader("1. Bảng điểm sinh viên")
bang_hien_thi = df.rename(columns={
    "Ho_ten": "Họ và tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})
st.dataframe(bang_hien_thi, use_container_width=True, hide_index=True)

st.subheader("2. Thống kê kết quả")
c1, c2, c3 = st.columns(3)
c1.metric("Điểm trung bình lớp", f"{diem_trung_binh:.2f}")
c2.metric("Số sinh viên đạt (≥ 5)", f"{so_sv_dat}/10")
c3.metric("Tổng số sinh viên", len(df))

c4, c5 = st.columns(2)
c4.success(
    f"Điểm cao nhất: {sv_cao_nhat['Ho_ten']} "
    f"({sv_cao_nhat['Tong_ket']:.2f} điểm)"
)
c5.info(
    f"Điểm thấp nhất: {sv_thap_nhat['Ho_ten']} "
    f"({sv_thap_nhat['Tong_ket']:.2f} điểm)"
)

st.subheader("3. Tra cứu thông tin từng sinh viên")
ten_chon = st.selectbox("Chọn sinh viên:", df["Ho_ten"].tolist())
sv = df.loc[df["Ho_ten"] == ten_chon].iloc[0]

d1, d2, d3, d4 = st.columns(4)
d1.metric("Chuyên cần", f"{sv['Chuyen_can']:.2f}")
d2.metric("Giữa kỳ", f"{sv['Giua_ky']:.2f}")
d3.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.2f}")
d4.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
st.write(f"**Xếp loại:** {sv['Xep_loai']}")

st.subheader("4. Biểu đồ điểm tổng kết")
st.pyplot(fig, clear_figure=False)

# Thay hai thông tin dưới đây bằng thông tin thật của người nộp bài.
st.markdown("---")
st.markdown(
    "<div style='text-align:center; color:gray; font-size:12px;'>"
    "Người thực hiện: Đinh Kiều My | MSSV: 051308012261"
    "</div>",
    unsafe_allow_html=True
)
