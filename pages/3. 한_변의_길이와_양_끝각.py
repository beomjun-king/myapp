import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.title("한 변의 길이와 양 끝 각으로 삼각형 그리기")

c = st.number_input("변 c의 길이", min_value=0.1, step=0.1)
A_deg = st.number_input("각 A (도)", min_value=0.1, max_value=179.9, step=0.1)
B_deg = st.number_input("각 B (도)", min_value=0.1, max_value=179.9, step=0.1)

if st.button("삼각형 그리기"):
    if A_deg + B_deg >= 180:
        st.error("각 A와 B의 합이 180도 이상이면 삼각형을 만들 수 없습니다.")
    else:
        A = np.radians(A_deg)
        B = np.radians(B_deg)
        C = np.pi - A - B
        
        # 변의 길이 계산
        a = c * np.sin(A) / np.sin(C)
        b = c * np.sin(B) / np.sin(C)
        
        # 좌표: A(0,0), B(c,0), C(b*cosA, b*sinA)
        cx = b * np.cos(A)
        cy = b * np.sin(A)
        points = np.array([[0, 0], [c, 0], [cx, cy]])

        fig, ax = plt.subplots()
        ax.plot(points[:,0], points[:,1], 'k-', linewidth=2)
        ax.fill(points[:,0], points[:,1], 'lightblue', alpha=0.5)

        # 변 길이 시각화: c(AB) 점선, a(BC) 실선, b(CA) 실선 (B의 대변은 AC)
        ax.plot([0, c], [0, 0], 'k--', linewidth=2)  # AB: c
        ax.plot([c, cx], [0, cy], 'k-', linewidth=2)  # BC: a
        ax.plot([cx, 0], [cy, 0], 'k-', linewidth=2)  # CA: b (B 대변 실선)

        # 변 길이 텍스트: 각 변 중간, 외부 방향으로 이동
        centroid = points.mean(axis=0)
        # AB (c)
        ab_mid = np.array([c/2, 0.0])
        ab_normal = np.array([0.0, -1.0])  # 아래쪽
        ax.text(ab_mid[0] + ab_normal[0]*0.2, ab_mid[1] + ab_normal[1]*0.2, f'{c:.2f}', ha='center', va='top', fontsize=12)

        # BC (a)
        bc_mid = np.array([(c + cx)/2, cy/2])
        bc_vec = np.array([cx-c, cy-0])
        bc_normal = np.array([-bc_vec[1], bc_vec[0]])
        if np.dot(bc_normal, centroid - bc_mid) > 0:
            bc_normal = -bc_normal
        bc_normal = bc_normal / np.linalg.norm(bc_normal)
        ax.text(bc_mid[0] + bc_normal[0]*0.28, bc_mid[1] + bc_normal[1]*0.28, f'{a:.2f}', ha='center', va='center', fontsize=12)

        # CA (b)
        ca_mid = np.array([cx/2, cy/2])
        ca_vec = np.array([0-cx, 0-cy])
        ca_normal = np.array([-ca_vec[1], ca_vec[0]])
        if np.dot(ca_normal, centroid - ca_mid) > 0:
            ca_normal = -ca_normal
        ca_normal = ca_normal / np.linalg.norm(ca_normal)
        ax.text(ca_mid[0] + ca_normal[0]*0.28, ca_mid[1] + ca_normal[1]*0.28, f'{b:.2f}', ha='center', va='center', fontsize=12)

        # 각도 텍스트 (꼭짓점 바깥으로)
        outside_offset = 0.12
        ax.text(-outside_offset, -outside_offset, f'{A_deg:.1f}°', ha='right', va='top', fontsize=10)  # A
        ax.text(c + outside_offset, -outside_offset, f'{B_deg:.1f}°', ha='left', va='top', fontsize=10)  # B
        # C는 삼각형 외부로 반대 방향
        c_out_dir = np.array([cx - c/2, cy - 0.0])
        c_out_dir = c_out_dir / np.linalg.norm(c_out_dir) * outside_offset
        ax.text(cx + c_out_dir[0], cy + c_out_dir[1], f'{np.degrees(C):.1f}°', ha='left', va='bottom', fontsize=10)  # C

        # 각도 표시용 원호(arc)
        arc_r = min(c, b, 0.5) * 0.4

        def draw_arc(center, start_deg, end_deg):
            ang = np.linspace(np.radians(start_deg), np.radians(end_deg), 40)
            x = center[0] + arc_r * np.cos(ang)
            y = center[1] + arc_r * np.sin(ang)
            ax.plot(x, y, color='k', lw=1.0)

        if abs(A_deg - 90) > 0.5:
            draw_arc((0, 0), 0, A_deg)

        if abs(B_deg - 90) > 0.5:
            draw_arc((c, 0), 180, 180 - B_deg)

        if abs(np.degrees(C) - 90) > 0.5:
            theta_CA = np.degrees(np.arctan2(-cy, -cx))
            draw_arc((cx, cy), theta_CA, theta_CA + np.degrees(C))


        # 직각 표시
        def draw_right_angle(center, v1, v2, size=0.12):
            u1 = v1 / np.linalg.norm(v1)
            u2 = v2 / np.linalg.norm(v2)
            p1 = center + u1 * size
            p2 = p1 + u2 * size
            p3 = center + u2 * size
            ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color='k', lw=1.0)

        if abs(A_deg - 90) < 0.5:
            draw_right_angle(np.array([0.0, 0.0]), np.array([c, 0.0]), np.array([cx, cy]))
        if abs(B_deg - 90) < 0.5:
            draw_right_angle(np.array([c, 0.0]), np.array([-c, 0.0]), np.array([cx-c, cy]))
        if abs(np.degrees(C) - 90) < 0.5:
            draw_right_angle(np.array([cx, cy]), np.array([-cx, -cy]), np.array([c-cx, -cy]))

        # 축 범위 자동 확대 -> 삼각형이 잘리지 않도록 보장
        x_min = min(0, c, cx)
        x_max = max(0, c, cx)
        y_min = min(0, cy)
        y_max = max(0, cy)
        margin = max(x_max - x_min, y_max - y_min) * 0.25 + 0.2

        ax.axis('equal')
        ax.set_xlim(x_min - margin, x_max + margin)
        ax.set_ylim(y_min - margin, y_max + margin)
        ax.axis('off')

        st.pyplot(fig)
