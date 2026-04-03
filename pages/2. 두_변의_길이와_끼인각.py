import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

st.title("두 변의 길이와 끼인각으로 삼각형 그리기")

a = st.number_input("변 a의 길이", min_value=0.1, step=0.1)
b = st.number_input("변 b의 길이", min_value=0.1, step=0.1)
C_deg = st.number_input("끼인각 C (도)", min_value=0.1, max_value=179.9, step=0.1)

if st.button("삼각형 그리기"):
    C = np.radians(C_deg)
    c = np.sqrt(a**2 + b**2 - 2*a*b*np.cos(C))
    
    # 각도 계산
    A = np.arccos((b**2 + c**2 - a**2) / (2*b*c))
    B = np.arccos((a**2 + c**2 - b**2) / (2*a*c))
    
    # 좌표: A(0,0), B(c,0), C(b*cos(A), b*sin(A))
    points = np.array([[0, 0], [c, 0], [b*np.cos(A), b*np.sin(A)]])
    
    fig, ax = plt.subplots()
    ax.plot(points[:,0], points[:,1], 'k-', linewidth=2)
    ax.fill(points[:,0], points[:,1], 'lightblue', alpha=0.5)

    # 변의 길이 표시 (점선 + 위치 외부)
    ax.plot([0, c], [0, 0], 'k--', linewidth=2)
    ax.text(c/2, -0.2, f'{c:.2f}', ha='center', va='top', fontsize=12)

    # a (AC)
    ax.plot([0, b*np.cos(A)], [0, b*np.sin(A)], 'k-', linewidth=2)  # 실선으로 변경
    a_mid = np.array([b*np.cos(A)/2, b*np.sin(A)/2])
    a_dir = np.array([-b*np.sin(A), b*np.cos(A)])
    a_dir = a_dir / np.linalg.norm(a_dir) * 0.35
    ax.text(a_mid[0] + a_dir[0], a_mid[1] + a_dir[1], f'{a:.2f}', ha='center', va='center', fontsize=12)

    # b (BC)
    ax.plot([c, b*np.cos(A)], [0, b*np.sin(A)], 'k--', linewidth=2)
    b_mid = np.array([(c + b*np.cos(A))/2, b*np.sin(A)/2])
    b_dir = np.array([b*np.sin(A), c - b*np.cos(A)])
    b_dir = b_dir / np.linalg.norm(b_dir) * 0.35
    ax.text(b_mid[0] + b_dir[0], b_mid[1] + b_dir[1], f'{b:.2f}', ha='center', va='center', fontsize=12)

    # 각도 표시 (삼각형 밖)
    outside_offset = 0.12
    ax.text(-outside_offset, -outside_offset, f'{np.degrees(A):.1f}°', ha='right', va='top', fontsize=12)
    ax.text(c + outside_offset, -outside_offset, f'{np.degrees(B):.1f}°', ha='left', va='top', fontsize=12)
    cx = b*np.cos(A)
    cy = b*np.sin(A)
    # C 꼭짓점 밖(바깥쪽 방향으로 오프셋)
    c_out_dir = np.array([cx - c/2, cy - 0])
    c_out_dir = c_out_dir / np.linalg.norm(c_out_dir) * outside_offset
    ax.text(cx + c_out_dir[0], cy + c_out_dir[1], f'{C_deg:.1f}°', ha='left', va='bottom', fontsize=12)

    # 각도 표시용 원호(arc)
    arc_r = min(c, b*np.sin(A), 0.5)

    def draw_arc(center, start_deg, end_deg):
        ang = np.linspace(np.radians(start_deg), np.radians(end_deg), 40)
        x = center[0] + arc_r * np.cos(ang)
        y = center[1] + arc_r * np.sin(ang)
        ax.plot(x, y, color='k', lw=1.5)

    # A 각: AB(0°) ~ AC(A°)
    if abs(np.degrees(A) - 90) > 0.5:
        draw_arc((0,0), 0, np.degrees(A))

    # B 각: BA(180°) ~ BC
    bc_angle = np.degrees(np.arctan2(b*np.sin(A), b*np.cos(A) - c))
    if bc_angle < 0:
        bc_angle += 360
    # 내부 각이 작은 쪽으로 그리기
    start_b, end_b = sorted((bc_angle, 180))
    if abs(np.degrees(B) - 90) > 0.5:
        draw_arc((c,0), start_b, end_b)

    # C 각: CA ~ CB
    ca_angle = np.degrees(np.arctan2(-b*np.sin(A), -b*np.cos(A)))
    cb_angle = np.degrees(np.arctan2(-b*np.sin(A), c - b*np.cos(A)))
    if ca_angle < 0:
        ca_angle += 360
    if cb_angle < 0:
        cb_angle += 360
    # 내부 각이 C도에 가까운 쪽으로
    # 입력 순서 조정
    if abs((cb_angle - ca_angle) % 360 - np.degrees(C)) < abs((ca_angle - cb_angle) % 360 - np.degrees(C)):
        start_c, end_c = ca_angle, cb_angle
    else:
        start_c, end_c = cb_angle, ca_angle
    if start_c > end_c:
        start_c, end_c = end_c, start_c
    if abs(C_deg - 90) > 0.5:
        draw_arc((b*np.cos(A), b*np.sin(A)), start_c, end_c)

    def draw_right_angle(center, v1, v2, size=0.15):
        u1 = v1 / np.linalg.norm(v1)
        u2 = v2 / np.linalg.norm(v2)
        p1 = center + u1 * size
        p2 = p1 + u2 * size
        p3 = center + u2 * size
        ax.plot([p1[0], p2[0], p3[0]], [p1[1], p2[1], p3[1]], color='k', lw=1.5)

    if abs(np.degrees(A) - 90) < 1e-2:
        draw_right_angle(np.array([0.0, 0.0]), np.array([c, 0.0]), np.array([cx, cy]), 0.15)
    if abs(np.degrees(B) - 90) < 1e-2:
        draw_right_angle(np.array([c, 0.0]), np.array([-c, 0.0]), np.array([cx-c, cy]), 0.15)
    if abs(C_deg - 90) < 1e-2:
        draw_right_angle(np.array([cx, cy]), np.array([-cx, -cy]), np.array([c-cx, -cy]), 0.15)

    ax.axis('equal')
    ax.set_xlim(-0.5, c + 0.5)
    ax.set_ylim(-0.5, max(b*np.sin(A), 0) + 0.5)
    ax.axis('off')
    
    st.pyplot(fig)
