import streamlit as st

# 1. 웹 브라우저 탭 설정 (제목과 아이콘 설정)
st.set_page_config(
    page_title="석리송의 멋진 웹앱",
    page_icon="🚀",
    layout="centered"
)

# 2. CSS 스타일을 활용한 세련된 타이틀과 서브타이틀 생성
st.markdown("""
    <style>
    .main-title {
        font-size: 45px;
        font-weight: 900;
        background: linear-gradient(45deg, #FF4B4B, #FF8F00);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 5px;
    }
    .subtitle {
        font-size: 18px;
        color: #666666;
        text-align: center;
        margin-bottom: 30px;
    }
    </style>
""", unsafe_allow_html=True)

# 화면에 타이틀과 소개글 출력
st.markdown('<div class="main-title">🚀 석리송의 우주 최강 웹앱 🚀</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Streamlit으로 직접 디자인한 나만의 특별한 공간입니다!</div>', unsafe_allow_html=True)

# 3. 왼쪽 사이드바 메뉴 구성
with st.sidebar:
    st.header("⚙️ 컨트롤 패널")
    st.write("웹앱의 분위기를 직접 제어해보세요!")
    
    # 사용자의 기분을 선택하는 드롭다운 메뉴
    feeling = st.selectbox(
        "오늘의 기분은 어떤가요?",
        ["행복해요 😊", "열정 가득 🔥", "차분해요 ☕", "신나요 🎉"]
    )
    
    st.markdown("---")
    st.info("💡 **Tip**: Streamlit의 다양한 위젯을 활용하면 사용자와 상호작용하는 앱을 쉽게 만들 수 있어요!")

# 4. 메인 화면 레이아웃 나누기 (2개의 열 생성)
col1, col2 = st.columns(2)

with col1:
    st.subheader("👋 반갑습니다!")
    # 기존 메시지를 조금 더 멋지게 표현
    st.info("**안녕하세요!!!!!!!! 😎**\n\n이렇게 세련된 레이아웃도 코드 단 몇 줄로 완성할 수 있답니다. 함께 파이썬의 세계를 탐구해보아요!")

with col2:
    st.subheader("💡 오늘의 기분 메시지")
    # 사이드바에서 선택한 기분에 따라 다른 메시지 출력하기
    if feeling == "행복해요 😊":
        st.success("행복은 나눌수록 커집니다! 오늘 하루도 주변에 긍정 에너지를 전파해보세요!")
    elif feeling == "열정 가득 🔥":
        st.error("불타오르는 열정! 이 기세로 오늘 배울 내용도 완벽하게 정복해볼까요?")
    elif feeling == "차분해요 ☕":
        st.warning("차분한 음악과 함께 코딩에 몰입하기 아주 좋은 날이네요.")
    elif feeling == "신나요 🎉":
        st.success("예이! 축하할 일이 가득한 신나는 하루를 보내시길 바랍니다!")

# 5. 인터랙티브 이벤트 및 화려한 애니메이션 효과
st.markdown("---")
st.subheader("🎈 특별한 응원 메시지 받기")

# 사용자에게 이름을 입력받는 입력란
user_name = st.text_input("당신의 이름을 알려주세요!", placeholder="이름을 입력하세요.")

# 버튼 클릭 시 애니메이션 및 메시지 팝업
if st.button("✨ 여기를 클릭해서 응원 받기! ✨"):
    # 화면 전체에 풍선이 날아다니는 효과 실행!
    st.balloons()
    
    # 예쁜 성공 메시지 박스 출력
    if user_name:
        st.success(f"🌟 **{user_name}**님, 오늘 하루도 누구보다 빛나고 멋지게 보낼 거예요! 항상 응원합니다! 🌟")
    else:
        st.success("🌟 오늘 하루도 누구보다 빛나고 멋지게 보낼 거예요! 항상 응원합니다! 🌟")
