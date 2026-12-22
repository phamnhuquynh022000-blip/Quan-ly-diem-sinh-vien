
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==================================
# 1. CẤU HÌNH WEBSITE
# ==================================

st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="📚",
    layout="wide"
)

# ==================================
# 2. TẠO DỮ LIỆU SINH VIÊN
# ==================================

data = {
    "Ho_ten": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang"
    ],

    "Chuyen_can": [
        9.0, 8.5, 7.0, 9.5, 8.0,
        6.5, 9.0, 7.5, 5.5, 8.5
    ],

    "Giua_ky": [
        8.0, 7.5, 8.0, 9.0, 7.0,
        7.0, 8.5, 6.5, 6.0, 9.0
    ],

    "Cuoi_ky": [
        8.5, 8.0, 7.5, 9.0, 7.5,
        6.0, 9.5, 7.0, 5.0, 9.5
    ]
}

df = pd.DataFrame(data)

# ==================================
# 3. TÍNH ĐIỂM TỔNG KẾT
# ==================================

df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]
).round(2)

# ==================================
# 4. XẾP LOẠI SINH VIÊN
# ==================================

def xep_loai(diem):

    if diem >= 8.5:
        return "Giỏi"

    elif diem >= 7.0:
        return "Khá"

    elif diem >= 5.0:
        return "Trung bình"

    else:
        return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# ==================================
# 5. TIÊU ĐỀ WEBSITE
# ==================================

st.title("📚 QUẢN LÝ ĐIỂM SINH VIÊN")

st.write(
    "Hệ thống quản lý và tra cứu kết quả học tập sinh viên."
)

st.divider()

# ==================================
# 6. HIỂN THỊ BẢNG ĐIỂM
# ==================================

st.header("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    "Ho_ten": "Họ tên",
    "Chuyen_can": "Chuyên cần",
    "Giua_ky": "Giữa kỳ",
    "Cuoi_ky": "Cuối kỳ",
    "Tong_ket": "Tổng kết",
    "Xep_loai": "Xếp loại"
})

st.dataframe(
    bang_diem,
    use_container_width=True,
    hide_index=True
)

# ==================================
# 7. THỐNG KÊ KẾT QUẢ
# ==================================

st.header("2. Thống kê kết quả")

diem_tb = df["Tong_ket"].mean()

sv_max = df.loc[df["Tong_ket"].idxmax()]

sv_min = df.loc[df["Tong_ket"].idxmin()]

so_dat = int((df["Tong_ket"] >= 5).sum())

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", f"{diem_tb:.2f}")

col2.metric("Điểm cao nhất", f"{sv_max['Tong_ket']:.2f}")

col3.metric("Điểm thấp nhất", f"{sv_min['Tong_ket']:.2f}")

col4.metric("Sinh viên đạt", f"{so_dat}/10")

st.write("Sinh viên có điểm cao nhất:", sv_max["Ho_ten"])

st.write("Sinh viên có điểm thấp nhất:", sv_min["Ho_ten"])

st.divider()

# ==================================
# 8. TRA CỨU SINH VIÊN
# ==================================

st.header("3. Tra cứu thông tin sinh viên")

ten_chon = st.selectbox(
    "Chọn sinh viên cần tra cứu:",
    df["Ho_ten"].tolist()
)

sv = df[df["Ho_ten"] == ten_chon].iloc[0]

st.subheader("Kết quả học tập: " + ten_chon)

c1, c2, c3 = st.columns(3)

c1.metric("Điểm chuyên cần", f"{sv['Chuyen_can']:.1f}")

c2.metric("Điểm giữa kỳ", f"{sv['Giua_ky']:.1f}")

c3.metric("Điểm cuối kỳ", f"{sv['Cuoi_ky']:.1f}")

c4, c5 = st.columns(2)

c4.metric("Điểm tổng kết", f"{sv['Tong_ket']:.2f}")

c5.metric("Xếp loại", sv["Xep_loai"])

st.divider()

# ==================================
# 9. VẼ BIỂU ĐỒ
# ==================================

st.header("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(df["Ho_ten"], df["Tong_ket"])

ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")

ax.set_xlabel("Họ tên sinh viên")

ax.set_ylabel("Điểm tổng kết")

ax.set_ylim(0, 10)

ax.grid(axis="y", linestyle="--", alpha=0.4)

plt.tight_layout()

st.pyplot(fig)

plt.close(fig)

# ==================================
# 10. THÔNG TIN NGƯỜI THỰC HIỆN
# ==================================

st.divider()

st.caption("BÀI TẬP THỰC HÀNH PYTHON")

st.caption("Người thực hiện: Phạm Như Quỳnh")

st.caption("MSSV: 051308013870")
