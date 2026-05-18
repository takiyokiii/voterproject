import streamlit as st
import joblib
import numpy as np

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="Suriin, Huwag Sambahin",
    layout="centered"
)

# ======================================
# LOAD MODEL
# ======================================

model = joblib.load("voter_model.pkl")
scaler = joblib.load("scaler.pkl")

if "show_result" not in st.session_state:
    st.session_state.show_result = False

# ======================================
# STYLING
# ======================================

st.markdown("""
<style>

.block-container{
    max-width:900px;
    padding-top:2rem;
}

.header-box{
    padding:25px;
    border-radius:18px;
    border:1px solid rgba(120,120,120,.25);
    margin-bottom:25px;
}

.info-box{
    padding:14px;
    border-left:4px solid #4f46e5;
    border-radius:10px;
    background:rgba(120,120,120,.08);
    margin-bottom:10px;
}

.small{
opacity:.8;
}

.stButton>button{
width:100%;
height:52px;
border-radius:10px;
font-size:16px;
font-weight:600;
}

</style>
""", unsafe_allow_html=True)

# ======================================
# MAPPINGS
# ======================================

frequency = {
"Hindi Kailanman":1,
"Bihira":2,
"Minsan":3,
"Madalas":4,
"Palagi":5
}

source_map = {
"Pamilya / Kaibigan":0,
"News Websites":1,
"Radyo":2,
"Social Media":3,
"Telebisyon":4
}

voted_map = {
"Hindi":0,
"Oo":1
}

# ======================================
# HEADER
# ======================================

st.markdown("""

<div class='header-box'>

<h1>Suriin, Huwag Sambahin</h1>

<div class='small'>

Itinataguyod ang responsable, mapanuri, at matalinong pagboto gamit ang pagsusuri sa kaalaman at gawi ng mga botante.

Layunin ng sistemang ito na hikayatin ang mga mamamayan na maging bukas ang pag-iisip, mapanuri sa impormasyon, at bumoto batay sa ebidensya at tamang impormasyon.

</div>

</div>

""", unsafe_allow_html=True)

st.write("""

Hindi layunin ng sistemang ito na sabihin kung sino ang dapat iboto.

Layunin nitong hikayatin ang mga botante na:

• magsuri ng impormasyon

• maging mapanuri

• iwasan ang fake news

• suriin ang track record ng kandidato

• maging responsable sa pagboto

""")

st.divider()

# ======================================
# FORM
# ======================================

st.subheader(
"Pagsusuri ng Kamalayan ng Botante"
)

st.caption(
"Sumagot nang tapat. Susuriin ng sistema ang iyong mga gawi sa pagkuha at pagsusuri ng impormasyon."
)

col1,col2=st.columns(2)

with col1:

    age=st.number_input(
    "Edad",
    18,
    80,
    21
    )

    voted=st.selectbox(
    "Nakaboto ka na ba dati?",
    list(voted_map.keys())
    )

    source=st.selectbox(
    "Pangunahing pinagkukunan ng impormasyon",
    list(source_map.keys())
    )

    news=st.selectbox(
    "Gaano ka kadalas sumubaybay sa balitang pampulitika?",
    list(frequency.keys())
    )

    fact=st.selectbox(
    "Gaano ka kadalas mag fact-check ng impormasyon?",
    list(frequency.keys())
    )


with col2:

    compare=st.selectbox(
    "Gaano ka kadalas magkumpara ng iba't ibang sources?",
    list(frequency.keys())
    )

    research=st.selectbox(
    "Gaano ka kadalas magsaliksik tungkol sa kandidato?",
    list(frequency.keys())
    )

    discussion=st.selectbox(
    "Gaano ka kadalas sumali sa usaping panlipunan?",
    list(frequency.keys())
    )

    govt=st.slider(
    "Kaalaman sa tungkulin ng gobyerno",
    1,5,3
    )

    fake=st.slider(
    "Kakayahang makilala ang fake news",
    1,5,3
    )


civic=st.slider(
"Interes sa mga isyung panlipunan",
1,5,3
)

predict=st.button(
"Suriin ang Kamalayan"
)

# ======================================
# PREDICTION
# ======================================

if predict:

    data=np.array([[

    age,
    voted_map[voted],
    frequency[news],
    source_map[source],
    frequency[fact],
    frequency[compare],
    frequency[research],
    govt,
    fake,
    frequency[discussion],
    civic

    ]])

    scaled=scaler.transform(data)

    pred=model.predict(
    scaled
    )[0]

    st.session_state.pred=pred

    st.session_state.scores=[

    frequency[news],
    frequency[fact],
    frequency[research],
    govt,
    fake,
    civic

    ]

    st.session_state.show_result=True

# ======================================
# RESULT
# ======================================

if st.session_state.show_result:

    st.divider()

    pred=st.session_state.pred
    scores=st.session_state.scores

    st.subheader(
    "Resulta ng Pagsusuri"
    )

    if pred==0:

        st.error(
        "Antas: Umuunlad pa ang Kamalayan sa Pagboto"
        )

        st.write("""

Ipinapakita ng resulta na may ilang gawi pa na maaaring mapabuti upang maging mas mapanuri at mas handa sa paggawa ng responsableng desisyon sa pagboto.

""")

    elif pred==1:

        st.warning(
        "Antas: Katamtamang Kamalayan sa Pagboto"
        )

        st.write("""

May positibong gawi sa pagkuha ng impormasyon ngunit may ilang aspeto pang maaaring palakasin.

""")

    else:

        st.success(
        "Antas: Matalinong Kamalayan sa Pagboto"
        )

        st.write("""

Ipinapakita ng resulta ang magandang gawi sa pagsusuri ng impormasyon at responsableng pagtingin sa mga isyu.

""")

    st.subheader(
    "Mga Rekomendasyon"
    )

    st.caption(
    "Ang matalinong pagboto ay nangangailangan ng bukas na pag-iisip, pagsusuri ng impormasyon, at responsableng pagdedesisyon."
    )

    recommendations=[]

    if scores[1]<=2:
        recommendations.append(
        "Ugaliing mag fact-check bago maniwala o magbahagi ng impormasyon."
        )

    if scores[2]<=2:
        recommendations.append(
        "Magsaliksik tungkol sa track record, plataporma, at kwalipikasyon ng kandidato."
        )

    if scores[4]<=2:
        recommendations.append(
        "Pag-aralan kung paano makilala ang fake news at misinformation."
        )

    if scores[0]<=2:
        recommendations.append(
        "Mas regular na sumubaybay sa mapagkakatiwalaang balita."
        )

    if scores[5]<=2:
        recommendations.append(
        "Makilahok sa usaping panlipunan at mga diskusyon tungkol sa bansa."
        )

    recommendations.append(
    "Panatilihing bukas ang isip at maging handang suriin ang ebidensya."
    )

    recommendations.append(
    "Iwasang bumoto batay lamang sa kasikatan, emosyon, o impluwensya ng iba."
    )

    recommendations.append(
    "Suriin ang nagawa ng kandidato, hindi lamang ang mga pangako."
    )

    for r in recommendations:

        st.markdown(
        f"""
<div class='info-box'>
{r}
</div>
""",
unsafe_allow_html=True
)

    st.subheader(
    "Paano Maging Matalinong Botante"
    )

    st.write("""

✓ Mag fact-check bago magbahagi ng impormasyon

✓ Suriin ang track record ng kandidato

✓ Ihambing ang iba't ibang sources

✓ Huwag magpadala sa fake news

✓ Makinig sa iba't ibang pananaw

✓ Maging bukas sa bagong impormasyon

✓ Unahin ang kapakanan ng bansa

✓ Bumoto batay sa ebidensya at hindi emosyon

""")

st.divider()

st.caption(
"Ang pagboto ay hindi lamang karapatan—ito ay responsibilidad para sa kinabukasan ng bansa."
)