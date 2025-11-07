import streamlit as st
import random
import math
from typing import Tuple


def factorial(n: int) -> int:
    if n < 0:
        raise ValueError("n must be non-negative")
    return math.factorial(n)


def nPr(n: int, r: int) -> int:
    if r > n or n < 0 or r < 0:
        return 0
    return factorial(n) // factorial(n - r)


def nCr(n: int, r: int) -> int:
    if r > n or n < 0 or r < 0:
        return 0
    return math.comb(n, r)


def nHr(n: int, r: int) -> int:
    # 중복조합: C(n + r - 1, r)
    if n <= 0 or r < 0:
        return 0
    return math.comb(n + r - 1, r)


def format_factorial(n: int) -> str:
    if n <= 1:
        return "1"
    return " × ".join(str(i) for i in range(n, 0, -1))


def generate_quiz() -> Tuple[str, Tuple[int, int], int, str]:
    """랜덤 문제 생성
    반환값: (문제유형, (n, r), 정답, 설명)
    유형: '순열', '조합', '중복조합'
    """
    type_ = random.choice(["순열", "조합", "중복조합"])
    if type_ == "중복조합":
        n = random.randint(2, 10)
        r = random.randint(1, 6)
        ans = nHr(n, r)
        explanation = f"중복조합 공식: C(n+r-1, r) = C({n}+{r}-1, {r}) = C({n+r-1}, {r}) = {ans}"
    else:
        n = random.randint(2, 12)
        r = random.randint(1, n)
        if type_ == "순열":
            ans = nPr(n, r)
            explanation = f"순열 공식: P(n,r)=n!/(n-r)! = {n}!/({n}-{r})! = {ans}"
        else:
            ans = nCr(n, r)
            explanation = f"조합 공식: C(n,r)=n!/(r!(n-r)!) = C({n},{r}) = {ans}"
    return type_, (n, r), ans, explanation


def make_choices(correct: int) -> list:
    # 정답 포함 4지선다 생성(중복 없이)
    choices = {correct}
    span = max(5, int(abs(correct) * 0.3) + 3)
    while len(choices) < 4:
        delta = random.randint(1, span)
        cand = correct + random.choice([-delta, delta])
        if cand >= 0:
            choices.add(cand)
    choices = list(choices)
    random.shuffle(choices)
    return choices


st.set_page_config(page_title="경우의 수 학습 앱", layout="wide")

if "score" not in st.session_state:
    st.session_state.score = 0
if "attempts" not in st.session_state:
    st.session_state.attempts = 0


def show_lesson():
    st.header("강의: 경우의 수 기초")
    st.subheader("1) 순열 (Permutation)")
    st.write(
        "순열은 순서가 중요한 경우의 수입니다. 서로 다른 n개 중에서 r개를 순서 있게 뽑는 경우의 수는 P(n, r) = n! / (n-r)! 입니다."
    )
    st.markdown("예: 3명 중에서 2명을 뽑아 순서를 정하면 P(3,2)=3×2=6")
    st.subheader("2) 조합 (Combination)")
    st.write(
        "조합은 순서를 고려하지 않는 경우의 수입니다. 서로 다른 n개 중에서 r개를 뽑는 경우의 수는 C(n, r) = n! / (r!(n-r)!) 입니다."
    )
    st.markdown("예: 3명 중에서 2명을 뽑으면 C(3,2)=3")
    st.subheader("3) 중복조합 (Combination with repetition)")
    st.write(
        "중복을 허용하여 r개를 고르는 경우의 수는 C(n+r-1, r) 입니다. 예: 사과 3종류에서 2개를 고를 때 중복 허용."
    )
    st.markdown("공식 요약: P(n,r), C(n,r), 중복조합 C(n+r-1, r)")


def show_calculator():
    st.header("계산기")
    col1, col2 = st.columns(2)
    with col1:
        n = st.number_input("n (원소 수)", min_value=0, max_value=1000, value=5)
        r = st.number_input("r (선택 수)", min_value=0, max_value=1000, value=3)
        typ = st.selectbox("유형", ["순열(P)", "조합(C)", "중복조합(H)", "중복순열(n^r)"])
        if st.button("계산"):
            if typ == "순열(P)":
                val = nPr(n, r)
                st.success(f"P({n},{r}) = {val}")
                st.write(f"풀이: {n}! / ({n}-{r})! = {format_factorial(n)} / {format_factorial(n-r)}")
            elif typ == "조합(C)":
                val = nCr(n, r)
                st.success(f"C({n},{r}) = {val}")
                st.write(f"풀이: n! / (r!(n-r)!)")
            elif typ == "중복조합(H)":
                val = nHr(n, r)
                st.success(f"중복조합 = C({n}+{r}-1, {r}) = {val}")
            else:
                val = n ** r
                st.success(f"n^r = {val}")


def show_practice():
    st.header("연습문제")
    if st.button("새 문제 생성"):
        st.session_state.quiz = generate_quiz()
        st.session_state.selected = None

    if "quiz" not in st.session_state:
        st.session_state.quiz = generate_quiz()

    type_, (n, r), ans, explanation = st.session_state.quiz
    st.write(f"문제 유형: **{type_}**")
    st.write(f"문제: {n}개 중에서 {r}개를 고르는 경우의 수는? ")

    choices = make_choices(ans)
    key = f"choice_{st.session_state.attempts}"
    sel = st.radio("선택지", choices, index=0, key=key)

    if st.button("제출"):
        st.session_state.attempts += 1
        if sel == ans:
            st.session_state.score += 1
            st.success("정답입니다 🎉")
        else:
            st.error(f"틀렸습니다. 정답은 {ans} 입니다.")
        st.info(explanation)

    st.write(f"점수: {st.session_state.score} / {st.session_state.attempts}")


def main():
    st.title("🔢 경우의 수 학습 앱")
    st.write("간단한 강의, 계산기, 그리고 문제 풀이를 통해 경우의 수를 연습하세요.")

    page = st.sidebar.selectbox("메뉴", ["강의", "계산기", "연습문제"])

    if page == "강의":
        show_lesson()
    elif page == "계산기":
        show_calculator()
    else:
        show_practice()


if __name__ == "__main__":
    main()

