import streamlit as st
import random
from gtts import gTTS
import io

st.set_page_config(page_title="LingoKids AI", page_icon="🌈")
st.title("🌈 LingoKids AI")
st.write("تعلم الإنجليزية و الفرنسية باللعب و بالصوت 🔊 ❤️")

WORDS = [
    ("Dog 🐶","كلب","Chien","Dog"),("Cat 🐱","قط","Chat","Cat"),("Bird 🐦","عصفور","Oiseau","Bird"),
    ("Fish 🐟","سمكة","Poisson","Fish"),("Lion 🦁","أسد","Lion","Lion"),("Tiger 🐯","نمر","Tigre","Tiger"),
    ("Elephant 🐘","فيل","Éléphant","Elephant"),("Monkey 🐵","قرد","Singe","Monkey"),("Rabbit 🐰","أرنب","Lapin","Rabbit"),
    ("Horse 🐴","حصان","Cheval","Horse"),("Cow 🐄","بقرة","Vache","Cow"),("Sheep 🐑","خروف","Mouton","Sheep"),
    ("Duck 🦆","بطة","Canard","Duck"),("Chicken 🐔","دجاجة","Poule","Chicken"),("Mouse 🐭","فأر","Souris","Mouse"),
    ("Snake 🐍","أفعى","Serpent","Snake"),("Frog 🐸","ضفدع","Grenouille","Frog"),("Butterfly 🦋","فراشة","Papillon","Butterfly"),
    ("Bee 🐝","نحلة","Abeille","Bee"),("Apple 🍎","تفاحة","Pomme","Apple"),("Banana 🍌","موز","Banane","Banana"),
    ("Orange 🍊","برتقال","Orange","Orange"),("Strawberry 🍓","فراولة","Fraise","Strawberry"),("Grapes 🍇","عنب","Raisin","Grapes"),
    ("Watermelon 🍉","بطيخ","Pastèque","Watermelon"),("Lemon 🍋","ليمون","Citron","Lemon"),("Mango 🥭","مانجو","Mangue","Mango"),
    ("Milk 🥛","حليب","Lait","Milk"),("Bread 🍞","خبز","Pain","Bread"),("Cheese 🧀","جبن","Fromage","Cheese"),
    ("Egg 🥚","بيضة","Oeuf","Egg"),("Rice 🍚","أرز","Riz","Rice"),("Water 💧","ماء","Eau","Water"),
    ("Sun ☀️","شمس","Soleil","Sun"),("Moon 🌙","قمر","Lune","Moon"),("Star ⭐","نجمة","Étoile","Star"),
    ("Cloud ☁️","سحابة","Nuage","Cloud"),("Rain 🌧️","مطر","Pluie","Rain"),("Snow ❄️","ثلج","Neige","Snow"),
    ("Red 🔴","أحمر","Rouge","Red"),("Blue 🔵","أزرق","Bleu","Blue"),("Green 🟢","أخضر","Vert","Green"),
    ("Yellow 🟡","أصفر","Jaune","Yellow"),("Pink 🩷","وردي","Rose","Pink"),("White ⚪","أبيض","Blanc","White"),
    ("Black ⚫","أسود","Noir","Black"),("Purple 🟣","بنفسجي","Violet","Purple"),("Orange 🟠","برتقالي","Orange","Orange"),
    ("Mom 👩","أمي","Maman","Mom"),("Dad 👨","أبي","Papa","Dad"),("Brother 👦","أخي","Frère","Brother"),
    ("Sister 👧","أختي","Soeur","Sister"),("Baby 👶","رضيع","Bébé","Baby"),("Friend 🧒","صديق","Ami","Friend"),
    ("Teacher 👩‍🏫","معلمة","Maîtresse","Teacher"),("Doctor 🩺","طبيب","Docteur","Doctor"),
    ("Book 📖","كتاب","Livre","Book"),("Pen 🖊️","قلم","Stylo","Pen"),("School 🏫","مدرسة","École","School"),
    ("House 🏠","بيت","Maison","House"),("Car 🚗","سيارة","Voiture","Car"),("Ball ⚽","كرة","Ballon","Ball"),
    ("Flower 🌸","وردة","Fleur","Flower"),("Tree 🌳","شجرة","Arbre","Tree"),("Sea 🌊","بحر","Mer","Sea"),
    ("Mountain ⛰️","جبل","Montagne","Mountain"),("Fire 🔥","نار","Feu","Fire"),("Key 🔑","مفتاح","Clé","Key"),
    ("Door 🚪","باب","Porte","Door"),("Chair 🪑","كرسي","Chaise","Chair"),("Table 🪑","طاولة","Table","Table"),
    ("Phone 📱","هاتف","Téléphone","Phone"),("Computer 💻","حاسوب","Ordinateur","Computer"),
    ("Happy 😊","سعيد","Heureux","Happy"),("Sad 😢","حزين","Triste","Sad"),("Big 🐘","كبير","Grand","Big"),
    ("Small 🐭","صغير","Petit","Small"),("Hot 🔥","ساخن","Chaud","Hot"),("Cold 🧊","بارد","Froid","Cold"),
    ("Fast ⚡","سريع","Rapide","Fast"),("Slow 🐢","بطيء","Lent","Slow"),
    ("Day 🌞","نهار","Jour","Day"),("Night 🌜","ليل","Nuit","Night"),
    ("Morning 🌅","صباح","Matin","Morning"),("Evening 🌇","مساء","Soir","Evening"),
    ("Today 📅","اليوم","Aujourd'hui","Today"),("Tomorrow 📅","غدا","Demain","Tomorrow"),
    ("Yesterday 📅","أمس","Hier","Yesterday"),("Week 📅","أسبوع","Semaine","Week"),
    ("Year 📅","سنة","Année","Year"),("Spring 🌸","ربيع","Printemps","Spring"),
    ("Summer ☀️","صيف","Été","Summer"),("Autumn 🍂","خريف","Automne","Autumn"),("Winter ❄️","شتاء","Hiver","Winter"),
    ("Monday 📅","الاثنين","Lundi","Monday"),("Tuesday 📅","الثلاثاء","Mardi","Tuesday"),
    ("Wednesday 📅","الأربعاء","Mercredi","Wednesday"),("Thursday 📅","الخميس","Jeudi","Thursday"),
    ("Friday 📅","الجمعة","Vendredi","Friday"),("Saturday 📅","السبت","Samedi","Saturday"),
    ("Sunday 📅","الأحد","Dimanche","Sunday"),
    ("January ❄️","يناير","Janvier","January"),("February ❤️","فبراير","Février","February"),
    ("March 🌸","مارس","Mars","March"),("April 🌧️","أبريل","Avril","April"),
    ("May 🌼","ماي","Mai","May"),("June ☀️","يونيو","Juin","June"),
    ("July ☀️","يوليوز","Juillet","July"),("August 🌴","غشت","Août","August"),
    ("September 🍂","شتنبر","Septembre","September"),("October 🎃","أكتوبر","Octobre","October"),
    ("November 🍁","نونبر","Novembre","November"),("December 🎄","دجنبر","Décembre","December"),
    ("Hello 👋","سلام","Bonjour","Hello"),("Goodbye 👋","مع السلامة","Au revoir","Goodbye"),
    ("Thank you 🙏","شكرا","Merci","Thank you"),("Please 🙏","من فضلك","S'il vous plaît","Please"),
    ("Yes ✅","نعم","Oui","Yes"),("No ❌","لا","Non","No"),
    ("Sorry 🥺","سمح ليا","Pardon","Sorry"),("Love ❤️","حب","Amour","Love"),
    ("Good morning 🌅","صباح الخير","Bonjour","Good morning"),
    ("Good night 🌙","تصبح على خير","Bonne nuit","Good night"),
    ("How are you? 😊","كيف داير؟","Comment ça va?","How are you"),
    ("I love you ❤️","كنبغيك","Je t'aime","I love you"),
    ("Eat 🍽️","ياكل","Manger","Eat"),("Drink 🥤","يشرب","Boire","Drink"),
    ("Sleep 😴","ينعس","Dormir","Sleep"),("Play 🎮","يلعب","Jouer","Play"),
    ("Run 🏃","يجري","Courir","Run"),("Walk 🚶","يمشي","Marcher","Walk"),
    ("Read 📖","يقرا","Lire","Read"),("Write ✍️","يكتب","Écrire","Write"),
    ("Sing 🎤","يغني","Chanter","Sing"),("Dance 💃","يرقص","Danser","Dance"),
    ("Hand ✋","يد","Main","Hand"),("Eye 👁️","عين","Oeil","Eye"),
    ("Nose 👃","أنف","Nez","Nose"),("Mouth 👄","فم","Bouche","Mouth"),
    ("Hair 💇","شعر","Cheveux","Hair"),("Foot 🦶","قدم","Pied","Foot"),("Heart ❤️","قلب","Coeur","Heart"),
]

def play(text, lang):
    q = urllib.parse.quote(text)
    url = f"https://translate.google.com/translate_tts?ie=UTF-8&q={q}&tl={lang}&client=tw-ob"
    st.audio(url, format="audio/mp3")

tab1, tab2, tab3 = st.tabs(["📚 كلمات","🎮 لعبة","🤖 اسأل AI"])

with tab1:
    if "word" not in st.session_state:
        st.session_state.word = random.choice(WORDS)
    w = st.session_state.word
    st.header(w[0])
    st.write(f"بالإنجليزية : {w[3]}")
    st.write(f"بالعربية : {w[1]}")
    st.write(f"بالفرنسية : {w[2]}")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔊 اسمع بالإنجليزية"):
            play(w[3], "en")
    with col2:
        if st.button("🔊 اسمع بالفرنسية"):
            play(w[2], "fr")
    if st.button("كلمة جديدة ➡️"):
        st.session_state.word = random.choice(WORDS)
        st.rerun()
    st.write(f"عندنا دابا {len(WORDS)} كلمة ! 🎉")

with tab2:
    st.header("شنو هي هاد الكلمة؟")
    if "quiz" not in st.session_state:
        st.session_state.quiz = random.choice(WORDS)
    q = st.session_state.quiz
    st.subheader(q[0])
    st.write("اسمع و جاوب 🔊")
    if st.button("🔊 اسمع الكلمة"):
        play(q[3], "en")
    choices = [q[1]] + random.sample([x[1] for x in WORDS if x[1]!=q[1]], 3)
    random.shuffle(choices)
    for c in choices:
        if st.button(c, key=c+q[0]):
            if c == q[1]:
                st.success("برافووو صحيح 🎉")
            else:
                st.error(f"لا، الصحيح هو : {q[1]}")
    if st.button("سؤال جديد 🔄"):
        st.session_state.quiz = random.choice(WORDS)
        st.rerun()

with tab3:
    st.header("اسأل AI")
    q = st.text_input("سوليني أي كلمة بغيتي بالعربية، مثال: قطة")
    if q:
        found = [x for x in WORDS if q.strip() in x[1]]
        if found:
            for f in found:
                st.write(f"**{f[0]}** : {f[3]} / {f[1]} / {f[2]}")
                if st.button(f"🔊 اسمع {f[3]}", key=f[3]):
                    play(f[3], "en")
        else:
            st.write("مازال ماعرفتش هاد الكلمة، غادي نتعلمها من بعد ❤️")

st.write("---")
st.write("Made with ❤️ by LingoKids AI")
# الشهور
st.header("📅 الشهور - Months")
months = ["January","February","March","April","May","June","July","August","September","October","November","December"]
months_ar = ["يناير","فبراير","مارس","أبريل","ماي","يونيو","يوليوز","غشت","شتنبر","أكتوبر","نونبر","دجنبر"]
choice = st.selectbox("اختاري الشهر", months)
i = months.index(choice)
st.write(f"**{choice}** : {months_ar[i]}")
tts = gTTS(choice, lang='en')
buf = io.BytesIO()
tts.write_to_fp(buf)
st.audio(buf, format='audio/mp3')
