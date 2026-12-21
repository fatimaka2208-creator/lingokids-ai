import streamlit as st
import random

st.set_page_config(page_title="LingoKids AI", page_icon="🌈")
st.title("🌈 LingoKids AI")
st.write("تعلم الإنجليزية و الفرنسية باللعب ❤️")

words = [
    ("Apple 🍎", "تفاحة", "Pomme"),
    ("Cat 🐱", "قطة", "Chat"),
    ("Dog 🐶", "كلب", "Chien"),
    ("Sun ☀️", "شمس", "Soleil"),
    ("Book 📚", "كتاب", "Livre"),
    ("Fish 🐟", "سمكة", "Poisson"),
]

tab1, tab2, tab3 = st.tabs(["📚 كلمات", "🎮 لعبة", "🤖 اسأل AI"])

with tab1:
    w = random.choice(words)
    st.subheader(w[0])
    st.write(f"بالعربية : **{w[1]}**")
    st.write(f"بالفرنسية : **{w[2]}**")
    if st.button("كلمة جديدة ➡️"):
        st.rerun()

with tab2:
    st.subheader("شنو هي Cat ؟")
    ans = st.radio("ختاري :", ["قطة 😺", "كلب 🐶", "تفاحة 🍎"])
    if st.button("جاوب"):
        if ans == "قطة 😺":
            st.success("برافووو 🎉 صحيحة!")
        else:
            st.error("حاولي عاود تاني ❤️")

with tab3:
    q = st.text_input("سولي : شنو هي Cat ؟")
    if st.button("جاوبني 🤖"):
        if "dog" in q.lower() or "كلب" in q:
            st.write("Dog هي كلب 🐶 ، و بالفرنسية Chien.")
        elif "apple" in q.lower() or "تفاح" in q:
            st.write("Apple هي تفاحة 🍎 ، و بالفرنسية Pomme.")
        else:
            st.write("Cat هي قطة 😺 ، و بالفرنسية Chat. برافو عليك!")

st.markdown("---")
st.caption("Made with ❤️ by LingoKids AI")
