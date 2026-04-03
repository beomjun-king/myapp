import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.title("삼각형의 세 변의 길이로 삼각형 그리기")

a = st.number_input("변 a의 길이", min_value=0.1, step=0.1)
b = st.number_input("변 b의 길이", min_value=0.1, step=0.1)
c = st.number_input("변 c의 길이", min_value=0.1, step=0.1)

if st.button("삼각형 그리기"):
    reasons = []
    if not (a + b > c):
        reasons.append(f"변 c({c})가 너무 큽니다. 삼각형을 만들려면 a + b > c 이어야 합니다. 현재: {a} + {b} = {a+b} ≤ {c}")
    if not (a + c > b):
        reasons.append(f"변 b({b})가 너무 큽니다. 삼각형을 만들려면 a + c > b 이어야 합니다. 현재: {a} + {c} = {a+c} ≤ {b}")
    if not (b + c > a):
        reasons.append(f"변 a({a})가 너무 큽니다. 삼각형을 만들려면 b + c > a 이어야 합니다. 현재: {b} + {c} = {b+c} ≤ {a}")
    
    if reasons:
        st.error("입력한 길이로는 삼각형을 만들 수 없습니다.")
        st.subheader("삼각형이 되지 않는 이유:")
        for reason in reasons:
            st.write(f"- {reason}")
    else:
        # 삼각형 좌표 계산
        # 점 A(0,0), B(c,0), C(x,y)
        x = (a**2 + c**2 - b**2) / (2 * c)
        y = np.sqrt(a**2 - x**2)
        
        points = np.array([[0, 0], [c, 0], [x, y]])
        
        fig, ax = plt.subplots()
        ax.plot(points[:,0], points[:,1], 'b-', linewidth=2)
        ax.fill(points[:,0], points[:,1], 'lightblue', alpha=0.5)
        
        # 변의 길이 표시
        # AB (변 c): (c/2, -0.1)
        ax.text(c/2, -0.1, f'{c}', ha='center', va='top', fontsize=12)
        # AC (변 a): (x/2, y/2)
        ax.text(x/2, y/2, f'{a}', ha='center', va='center', fontsize=12)
        # BC (변 b): ((c+x)/2, y/2)
        ax.text((c+x)/2, y/2, f'{b}', ha='center', va='center', fontsize=12)
        
        ax.axis('equal')
        ax.set_xlim(-0.5, c + 0.5)
        ax.set_ylim(-0.5, y + 0.5)
        ax.axis('off')  # 축 숨기기
        
        st.pyplot(fig)
