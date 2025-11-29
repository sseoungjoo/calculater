import streamlit as st
import math

st.title("🔢 다기능 계산기 웹앱")
st.write("사칙연산, 모듈러, 지수, 로그 연산을 지원합니다.")

# 입력값 받기
num1 = st.number_input("첫 번째 숫자 입력", value=0.0)
num2 = st.number_input("두 번째 숫자 입력", value=0.0)

# 연산 선택
operation = st.selectbox(
    "원하는 연산을 선택하세요",
    ["덧셈 (+)", "뺄셈 (-)", "곱셈 (*)", "나눗셈 (/)", 
     "모듈러 (%)", "지수 (**)", "로그 (log)"]
)

# 계산 버튼
if st.button("계산하기"):
    try:
        if operation == "덧셈 (+)":
            result = num1 + num2

        elif operation == "뺄셈 (-)":
            result = num1 - num2

        elif operation == "곱셈 (*)":
            result = num1 * num2

        elif operation == "나눗셈 (/)":
            if num2 == 0:
                result = "❌ 0으로 나눌 수 없습니다."
            else:
                result = num1 / num2

        elif operation == "모듈러 (%)":
            if num2 == 0:
                result = "❌ 0으로 나눌 수 없습니다."
            else:
                result = num1 % num2

        elif operation == "지수 (**)":
            result = num1 ** num2

        elif operation == "로그 (log)":
            if num1 <= 0 or num2 <= 0 or num2 == 1:
                result = "❌ 로그는 양수 입력 및 밑 ≠ 1 이어야 합니다."
            else:
                result = math.log(num1, num2)

        st.success(f"결과: {result}")

    except Exception as e:
        st.error(f"에러 발생: {e}")
