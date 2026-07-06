import streamlit as st

# Cấu hình giao diện ứng dụng
st.set_page_config(page_title="App Học Thì Hiện Tại Đơn", layout="centered", page_icon="📝")

st.title("📝 ỨNG DỤNG HỌC THÌ HIỆN TẠI ĐƠN")
st.subheader("(Simple Present Tense Master)")

tab1, tab2 = st.tabs(["📚 Lý thuyết cốt lõi", "✍️ Bài tập thực hành"])

with tab1:
    st.markdown("### 1. Công thức (Formula)")
    st.markdown("""
    | Loại câu | Chủ ngữ (S) | Động từ (V) / Tobe | Ví dụ (Example) |
    | :--- | :--- | :--- | :--- |
    | **Khẳng định** | I/You/We/They <br> He/She/It | V_nguyên thể <br> V_s/es | I **go** to school every day. <br> She **goes** to school every day. |
    | **Phủ định** | I/You/We/They <br> He/She/It | don't + V <br> doesn't + V | We **don't like** coffee. <br> He **doesn't like** coffee. |
    | **Nghi vấn** | I/You/We/They? <br> He/She/It? | Do + S + V? <br> Does + S + V? | **Do** you **play** tennis? <br> **Does** he **play** tennis? |
    """)
    st.markdown("---")
    st.markdown("### 2. Dấu hiệu nhận biết (Signal Words)")
    st.info("💡 Khi trong câu xuất hiện các trạng từ chỉ tần suất sau, ta chia thì Hiện tại đơn:")
    st.markdown("- *Always (luôn luôn), Usually (thường xuyên), Often (thường), Sometimes (thỉnh thoảng), Never (không bao giờ).*")
    st.markdown("- *Every day / Every week / Every month (Mỗi ngày/mỗi tuần/mỗi tháng).*")

with tab2:
    st.markdown("### ✍️ Kiểm tra kiến thức của Boss")
    
    questions = [
        {
            "id": 1,
            "quiz": "Câu 1: She _______ (go) to the gym every morning.",
            "options": ["go", "goes", "going", "gone"],
            "correct": "goes",
            "explain": "Chủ ngữ là 'She' (Ngôi thứ 3 số ít), động từ 'go' kết thúc bằng đuôi 'o' nên ta thêm 'es' thành 'goes'."
        },
        {
            "id": 2,
            "quiz": "Câu 2: They _______ (not like) eating spicy food.",
            "options": ["don't like", "doesn't like", "not like", "aren't like"],
            "correct": "don't like",
            "explain": "Chủ ngữ là 'They' (Số nhiều), thể phủ định ta dùng trợ động từ 'don't' cộng động từ nguyên thể."
        },
        {
            "id": 3,
            "quiz": "Câu 3: _______ you usually watch movies at night?",
            "options": ["Do", "Does", "Are", "Is"],
            "correct": "Do",
            "explain": "Chủ ngữ là 'You', câu hỏi nghi vấn với động từ thường 'watch' ta mượn trợ động từ 'Do'."
        }
    ]
    
    score = 0
    for q in questions:
        st.write(f"**{q['quiz']}**")
        user_choice = st.selectbox("Chọn đáp án đúng nhất:", ["-- Chọn đáp án --"] + q["options"], key=f"q_{q['id']}")
        
        if user_choice != "-- Chọn đáp án --":
            if user_choice == q["correct"]:
                st.success("🎉 Chính xác xuất sắc Boss ơi!")
                score += 1
            else:
                st.error(f"❌ Chưa đúng rồi ạ. Đáp án đúng phải là: **{q['correct']}**")
                st.caption(f"💡 *Giải thích:* {q['explain']}")
        st.markdown("---")
        
    if st.button("📊 Xem tổng kết điểm"):
        st.metric(label="Tổng số câu Boss trả lời đúng", value=f"{score} / {len(questions)}")
        if score == len(questions):
            st.balloons()
            st.success("🏆 Tuyệt vời! Boss đã Master hoàn toàn thì Hiện tại đơn!")