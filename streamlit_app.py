import random
import streamlit as st

st.set_page_config(page_title="간호부서 사주 & 추천 테스트", page_icon="🩺", layout="centered")

DEPARTMENTS = [
    "내과계 병동",
    "외과계 병동",
    "중환자실(ICU)",
    "응급실(ER)",
    "수술실(OR)",
    "모성·소아 파트",
    "외래·특수파트",
]

DEPT_PROFILES = {
    "내과계 병동": {
        "personality": "차분하게 흐름을 읽고 디테일을 놓치지 않는 세심한 성향",
        "strength": "약물·검사 수치·전신 증상의 변화를 꼼꼼히 살피고 환자·보호자에게 설명을 잘하는 힘",
        "weakness": "여러 환자의 복합적인 요구와 만성·다학제 협진 과정에서 우선순위를 잡다 지칠 수 있음",
    },
    "외과계 병동": {
        "personality": "실행력이 빠르고 변화하는 컨디션에 유연하게 대응하는 현실적인 성향",
        "strength": "수술 전후 회복 과정, 드레싱·배액관·통증 관리 등 눈에 보이는 변화에 빠르게 대처하는 감각",
        "weakness": "회전율이 빠르고 바쁜 시간대에 조기 이상·처치·교육이 겹치면 서두르다 놓치는 부분이 생길 수 있음",
    },
    "중환자실(ICU)": {
        "personality": "집중력이 높고 위기 상황에서도 침착하게 기준을 지키는 분석적 성향",
        "strength": "모니터링 수치와 인공호흡기·약물 반응 등 미세한 이상 신호를 포착해 깊이 있게 케어하는 힘",
        "weakness": "고도의 긴장과 소수 환자 집중이 이어지는 만큼 감정 소진이나 좁은 시야에 갇히기 쉬움",
    },
    "응급실(ER)": {
        "personality": "순발력이 뛰어나고 예측 불가한 상황에서도 결단을 내리는 기민한 성향",
        "strength": "짧은 시간 안에 핵심 정보를 파악하고 즉각적인 처치와 우선순위 결정을 내리는 추진력",
        "weakness": "계속되는 변수와 빠른 전환 속에서 기록·후속 확인을 건너뛰거나 체력이 급격히 떨어질 수 있음",
    },
    "수술실(OR)": {
        "personality": "정확성과 질서를 중시하고 한 가지 일에 몰입하는 집중형 성향",
        "strength": "무균술, 기구·절차 숙지, 짧은 호흡으로 명확하게 소통하며 수술 흐름을 받쳐주는 안정감",
        "weakness": "말로 길게 교감하는 일은 적고 정해진 프로토콜 안에서 긴장도가 오래 유지될 수 있음",
    },
    "모성·소아 파트": {
        "personality": "공감 능력이 풍부하고 부드러운 말투로 상대의 마음을 안심시키는 따뜻한 성향",
        "strength": "아이의 작은 반응과 보호자의 불안한 마음을 세심하게 읽고 정서적 지지를 건네는 힘",
        "weakness": "보호자의 감정이나 민감한 상황에 깊이 이입하다 보면 스스로 마음이 무거워질 수 있음",
    },
    "외래·특수파트": {
        "personality": "자기 페이스를 지키며 꾸준히 계획을 세워 실행하는 안정 지향적 성향",
        "strength": "규칙적인 생활 리듬 속에서 환자 교육, 상담, 특수 검사·관리 업무를 차분히 이어가는 힘",
        "weakness": "짧은 시간 안에 많은 사람을 응대하거나 반복 루틴 속에서 단조로움을 느낄 수 있음",
    },
}

QUESTIONS = [
    {
        "id": "q1_pace_tension",
        "factor": "업무 속도 및 긴장도 선호",
        "type": "scale",
        "prompt": "1. 긴박한 상황과 빠른 의사결정이 필요한 환경이 나에게 잘 맞는다. (1: 전혀 아니다 ~ 5: 매우 그렇다)",
        "weights": {"내과계 병동": -1, "외과계 병동": 0, "중환자실(ICU)": 2, "응급실(ER)": 3, "수술실(OR)": 1, "모성·소아 파트": 0, "외래·특수파트": -2},
    },
    {
        "id": "q2_multitask_focus",
        "factor": "멀티태스킹 vs 집중 케어",
        "type": "scale",
        "prompt": "2. 여러 명의 환자를 동시에 파악하며 우선순위를 조율하기보다, 소수에게 깊이 집중하는 편이다. (1: 다수 조율 선호 ~ 5: 소수 집중 선호)",
        "weights": {"내과계 병동": -2, "외과계 병동": -2, "중환자실(ICU)": 3, "응급실(ER)": -1, "수술실(OR)": 2, "모성·소아 파트": 0, "외래·특수파트": 1},
    },
    {
        "id": "q3_comm_style",
        "factor": "의사소통 방식",
        "type": "choice",
        "prompt": "3. 더 편하고 보람을 느끼는 소통 방식은?",
        "choices": {
            "1": "1) 환자·보호자와 대화하며 교육·정서적 지지하기",
            "2": "2) 의료진과 짧고 명확하게 소통하며 처치·술기에 집중하기",
        },
        "options": {
            "1": {"내과계 병동": 4, "외과계 병동": 2, "중환자실(ICU)": -2, "응급실(ER)": -1, "수술실(OR)": -4, "모성·소아 파트": 4, "외래·특수파트": 3},
            "2": {"내과계 병동": -1, "외과계 병동": 1, "중환자실(ICU)": 4, "응급실(ER)": 3, "수술실(OR)": 5, "모성·소아 파트": -1, "외래·특수파트": 0},
        },
    },
    {
        "id": "q4_age_group",
        "factor": "대상자 연령층에 따른 응대능력",
        "type": "choice",
        "prompt": "4. 가장 자신 있거나 선호하는 대상자 연령·응대 특성은?",
        "choices": {
            "1": "1) 성인·노인 환자 및 보호자 응대",
            "2": "2) 신생아·소아 및 민감한 보호자 소통",
            "3": "3) 환자 대면보다 수술·검사·기기 중심 환경",
        },
        "options": {
            "1": {"내과계 병동": 4, "외과계 병동": 4, "중환자실(ICU)": 2, "응급실(ER)": 2, "수술실(OR)": 0, "모성·소아 파트": -3, "외래·특수파트": 2},
            "2": {"내과계 병동": -2, "외과계 병동": -2, "중환자실(ICU)": 0, "응급실(ER)": 0, "수술실(OR)": -1, "모성·소아 파트": 6, "외래·특수파트": 1},
            "3": {"내과계 병동": -3, "외과계 병동": -3, "중환자실(ICU)": 1, "응급실(ER)": 0, "수술실(OR)": 6, "모성·소아 파트": -2, "외래·특수파트": 3},
        },
    },
    {
        "id": "q5_acuity_recovery",
        "factor": "질환의 급성도 및 회복 양상",
        "type": "choice",
        "prompt": "5. 선호하는 임상 경과 양상은?",
        "choices": {
            "1": "1) 단기간에 상태 변화가 크고 즉각적 처치 효과가 보이는 급성·응급 상황",
            "2": "2) 수술·처치 후 단계적으로 회복하거나 만성·지속 관리를 돕는 과정",
        },
        "options": {
            "1": {"내과계 병동": 0, "외과계 병동": 1, "중환자실(ICU)": 5, "응급실(ER)": 6, "수술실(OR)": 2, "모성·소아 파트": 1, "외래·특수파트": -2},
            "2": {"내과계 병동": 4, "외과계 병동": 4, "중환자실(ICU)": -2, "응급실(ER)": -3, "수술실(OR)": 1, "모성·소아 파트": 3, "외래·특수파트": 4},
        },
    },
    {
        "id": "q6_subject_strength",
        "factor": "전공 과목 흥미 및 강점",
        "type": "choice",
        "prompt": "6. 이론·실습에서 가장 흥미나 강점을 느끼는 분야는?",
        "choices": {
            "1": "1) 내과·약물·병태생리·만성질환 관리",
            "2": "2) 외과·해부·수술 전후 간호·상처/배액 관리",
            "3": "3) 중환자·응급·모니터링·심폐/순환/호흡 관리",
            "4": "4) 여성·아동·성장발달 또는 지역/특수·외래 영역",
        },
        "options": {
            "1": {"내과계 병동": 6, "외과계 병동": 0, "중환자실(ICU)": 1, "응급실(ER)": 0, "수술실(OR)": -1, "모성·소아 파트": 0, "외래·특수파트": 2},
            "2": {"내과계 병동": 0, "외과계 병동": 6, "중환자실(ICU)": 1, "응급실(ER)": 1, "수술실(OR)": 4, "모성·소아 파트": 0, "외래·특수파트": 0},
            "3": {"내과계 병동": -1, "외과계 병동": 0, "중환자실(ICU)": 6, "응급실(ER)": 6, "수술실(OR)": 2, "모성·소아 파트": 0, "외래·특수파트": -2},
            "4": {"내과계 병동": 0, "외과계 병동": -1, "중환자실(ICU)": -2, "응급실(ER)": -2, "수술실(OR)": -1, "모성·소아 파트": 5, "외래·특수파트": 5},
        },
    },
    {
        "id": "q7_shift_tolerance",
        "factor": "교대근무(3교대) 수용도",
        "type": "scale",
        "prompt": "7. 밤근무(Night)를 포함한 불규칙한 교대근무에도 생체리듬과 컨디션을 잘 유지할 자신이 있다. (1: 규칙적 근무 선호 ~ 5: 3교대 무리 없음)",
        "weights": {"내과계 병동": 1, "외과계 병동": 1, "중환자실(ICU)": 2, "응급실(ER)": 2, "수술실(OR)": -1, "모성·소아 파트": 1, "외래·특수파트": -4},
    },
    {
        "id": "q8_physical_load",
        "factor": "신체적 부담 및 체력",
        "type": "scale",
        "prompt": "8. 장시간 서 있기, 환자 이동·체위 변경, 빠른 동선 이동 등 체력 소모가 큰 업무를 감당할 수 있다. (1: 체력 부담 최소화 원함 ~ 5: 높은 활동량 가능)",
        "weights": {"내과계 병동": 0, "외과계 병동": 2, "중환자실(ICU)": 2, "응급실(ER)": 3, "수술실(OR)": 1, "모성·소아 파트": 0, "외래·특수파트": -2},
    },
    {
        "id": "q9_career_growth",
        "factor": "향후 진로 확장성",
        "type": "choice",
        "prompt": "9. 졸업 후 경력 설계에서 더 중시하는 방향은?",
        "choices": {
            "1": "1) 다양한 질환·간호 기본기를 폭넓게 다지는 범용 경력",
            "2": "2) 중환자·응급·수술·전문간호 등 고도화된 전문 영역 경력",
            "3": "3) 규칙적인 근무와 병행 가능한 자기계발·특수/외래 경력",
        },
        "options": {
            "1": {"내과계 병동": 5, "외과계 병동": 5, "중환자실(ICU)": 1, "응급실(ER)": 1, "수술실(OR)": -1, "모성·소아 파트": 1, "외래·특수파트": 0},
            "2": {"내과계 병동": 0, "외과계 병동": 1, "중환자실(ICU)": 5, "응급실(ER)": 5, "수술실(OR)": 4, "모성·소아 파트": 1, "외래·특수파트": -1},
            "3": {"내과계 병동": -2, "외과계 병동": -2, "중환자실(ICU)": -3, "응급실(ER)": -3, "수술실(OR)": 1, "모성·소아 파트": 0, "외래·특수파트": 6},
        },
    },
    {
        "id": "q10_preceptorship_culture",
        "factor": "교육 체계(프리셉터십) 및 부서 분위기",
        "type": "scale",
        "prompt": "10. 체계적인 단계별 교육(프리셉터십)과 정해진 매뉴얼 안에서 차근차근 배우는 것이 중요하다. (1: 자율·현장 적응형 ~ 5: 체계적 교육·피드백 중시)",
        "weights": {"내과계 병동": 2, "외과계 병동": 2, "중환자실(ICU)": 2, "응급실(ER)": -1, "수술실(OR)": 1, "모성·소아 파트": 1, "외래·특수파트": -1},
    },
    {
        "id": "q11_mbti",
        "factor": "MBTI 성향",
        "type": "choice",
        "prompt": "11. 나의 MBTI와 가장 가까운 성향은?",
        "choices": {
            "1": "1) E(외향) + J(계획/판단) : 사람들과 어울리며 일정을 척척 정리",
            "2": "2) E(외향) + P(탐색/인식) : 현장 분위기와 돌발 상황에 유연하게 반응",
            "3": "3) I(내향) + J(계획/판단) : 조용히 기준을 세워 차분하고 정확하게 처리",
            "4": "4) I(내향) + P(탐색/인식) : 혼자 집중할 시간이 필요하고 상황에 맞춰 적응",
        },
        "options": {
            "1": {"내과계 병동": 3, "외과계 병동": 3, "중환자실(ICU)": 1, "응급실(ER)": 2, "수술실(OR)": 0, "모성·소아 파트": 3, "외래·특수파트": 2},
            "2": {"내과계 병동": 0, "외과계 병동": 2, "중환자실(ICU)": 1, "응급실(ER)": 4, "수술실(OR)": -1, "모성·소아 파트": 2, "외래·특수파트": 0},
            "3": {"내과계 병동": 2, "외과계 병동": 1, "중환자실(ICU)": 4, "응급실(ER)": -1, "수술실(OR)": 4, "모성·소아 파트": 0, "외래·특수파트": 3},
            "4": {"내과계 병동": 1, "외과계 병동": 0, "중환자실(ICU)": 2, "응급실(ER)": 1, "수술실(OR)": 2, "모성·소아 파트": 0, "외래·특수파트": 3},
        },
    },
    {
        "id": "q12_interest_field",
        "factor": "평소 관심 분야 및 라이프스타일",
        "type": "choice",
        "prompt": "12. 평소 가장 관심이 가거나 끌리는 활동·관심사는?",
        "choices": {
            "1": "1) 건강정보·복약·생활습관 교육 및 상담",
            "2": "2) 응급처치·구조·심폐소생술·중증 모니터링",
            "3": "3) 기구·장비·해부/수술 과정·디지털/데이터 분석",
            "4": "4) 워라밸·취미·운동·자기계발 등 규칙적인 일상 유지",
        },
        "options": {
            "1": {"내과계 병동": 4, "외과계 병동": 1, "중환자실(ICU)": -1, "응급실(ER)": -1, "수술실(OR)": -2, "모성·소아 파트": 4, "외래·특수파트": 4},
            "2": {"내과계 병동": -1, "외과계 병동": 1, "중환자실(ICU)": 5, "응급실(ER)": 5, "수술실(OR)": 1, "모성·소아 파트": 0, "외래·특수파트": -2},
            "3": {"내과계 병동": -1, "외과계 병동": 2, "중환자실(ICU)": 3, "응급실(ER)": 1, "수술실(OR)": 5, "모성·소아 파트": -1, "외래·특수파트": 2},
            "4": {"내과계 병동": -1, "외과계 병동": -1, "중환자실(ICU)": -2, "응급실(ER)": -2, "수술실(OR)": 2, "모성·소아 파트": 0, "외래·특수파트": 5},
        },
    },
]

CHEER_MESSAGES = [
    "나는 어떤 간호부서와 잘 맞을까~??",
    "최고의 천재 간호사가 되기 위해 나와 잘 맞는 부서를 찾아보자!",
    "나에게 맞는 간호부서는 과연 무엇일까? 솔직하게 답변해보장",
]


def get_top_reasons(factor_map):
    score_and_factors = []
    for factor_name, pts in factor_map.items():
        if pts > 0:
            score_and_factors.append((pts, factor_name))
    score_and_factors.sort(reverse=True)

    if len(score_and_factors) == 0:
        return "전반적 균형"

    top_reasons = []
    for pts, factor_name in score_and_factors[:3]:
        top_reasons.append(f"{factor_name}(+{pts}점)")
    return ", ".join(top_reasons)


st.title("🩺 간호학과 학생을 위한 간호부서 사주 & 추천 앱")
st.write("12개 질문에 답하고 나에게 가장 잘 어울리는 간호 부서와 성향 풀이를 확인해 보세요!")
st.divider()

answers = {}

for idx, q in enumerate(QUESTIONS):
    st.subheader(q["prompt"])
    if q["type"] == "scale":
        answers[q["id"]] = st.slider(
            label="점수를 선택하세요 (1 ~ 5)",
            min_value=1,
            max_value=5,
            value=3,
            key=q["id"],
        )
    else:
        choice_keys = list(q["choices"].keys())
        answers[q["id"]] = st.radio(
            label="보기를 선택하세요",
            options=choice_keys,
            format_func=lambda k, c=q["choices"]: c[k],
            key=q["id"],
        )

    if idx + 1 == len(QUESTIONS) // 2:
        st.info(f"💡 {random.choice(CHEER_MESSAGES)}")

    st.write("")

if st.button("🔮 나의 추천 부서 & 사주 풀이 보기", type="primary", use_container_width=True):
    total_scores = {dept: 0 for dept in DEPARTMENTS}
    factor_scores = {dept: {q["factor"]: 0 for q in QUESTIONS} for dept in DEPARTMENTS}

    for q in QUESTIONS:
        factor_name = q["factor"]
        if q["type"] == "scale":
            centered = answers[q["id"]] - 3
            for dept, w in q["weights"].items():
                change = centered * w
                total_scores[dept] += change
                factor_scores[dept][factor_name] += change
        else:
            picked = answers[q["id"]]
            for dept, pts in q["options"][picked].items():
                total_scores[dept] += pts
                factor_scores[dept][factor_name] += pts

    score_ranking = []
    for dept_name, score_sum in total_scores.items():
        score_ranking.append((score_sum, dept_name))
    score_ranking.sort(reverse=True)

    st.balloons()
    st.divider()
    st.header("🏆 추천 결과 (상위 3개 부서)")

    for rank_idx in range(3):
        score_sum, dept_name = score_ranking[rank_idx]
        dept_kind = "외래·특수 파트" if dept_name == "외래·특수파트" else "병동·실무 파트"
        reason_str = get_top_reasons(factor_scores[dept_name])

        with st.container(border=True):
            st.markdown(f"### {rank_idx + 1}순위: {dept_name} `[{dept_kind}]` — **{score_sum}점**")
            st.write(f"**주요 매칭 요인:** {reason_str}")

    best_dept = score_ranking[0][1]
    profile = DEPT_PROFILES[best_dept]
    comment = (
        f"학생은 **{profile['personality']}**의 성격을 가지고 있고, "
        f"**{profile['strength']}**이라는 장점과 **{profile['weakness']}**라는 단점을 함께 가지고 있어서 "
        f"**'{best_dept}'**가 잘 어울릴 거 같아요!"
    )

    st.divider()
    st.header(f"🔮 [{best_dept}] 성향 & 사주 풀이")
    st.success(comment)
    st.write(f"- **성향 풀이:** {profile['personality']}")
    st.write(f"- **강점(장점):** {profile['strength']}")
    st.write(f"- **주의할 점(단점):** {profile['weakness']}")

    st.divider()
    st.subheader("📊 전체 부서 점수 비교")
    chart_data = {dept_name: score_sum for score_sum, dept_name in score_ranking}
    st.bar_chart(chart_data)
