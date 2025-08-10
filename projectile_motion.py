import gradio as gr
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import math

def calculate_projectile_motion(initial_velocity, angle_degrees, gravity=9.81):
    """
    투사체 운동 계산 함수
    
    Parameters:
    - initial_velocity (u): 초기 속도 (m/s)
    - angle_degrees (θ): 발사각 (도)
    - gravity (g): 중력가속도 (m/s²)
    
    Returns:
    - 궤적 그래프, 계산된 값들
    """
    
    # 각도를 라디안으로 변환
    angle_rad = math.radians(angle_degrees)
    
    # 주요 계산값들
    # 비행 시간: T = (2u sin θ)/g
    flight_time = (2 * initial_velocity * math.sin(angle_rad)) / gravity
    
    # 사거리: R = (u² sin 2θ)/g
    range_distance = (initial_velocity**2 * math.sin(2 * angle_rad)) / gravity
    
    # 최대 높이: H = (u² sin² θ)/(2g)
    max_height = (initial_velocity**2 * math.sin(angle_rad)**2) / (2 * gravity)
    
    # 궤적 계산을 위한 시간 배열
    t = np.linspace(0, flight_time, 100)
    
    # 위치 방정식
    # x = ut cos θ
    x = initial_velocity * np.cos(angle_rad) * t
    # y = ut sin θ - ½gt²
    y = initial_velocity * np.sin(angle_rad) * t - 0.5 * gravity * t**2
    
    # 궤도 방정식으로도 계산 (검증용)
    # y = x tan θ - (g/(2u² cos² θ))x²
    x_trajectory = np.linspace(0, range_distance, 100)
    y_trajectory = (x_trajectory * math.tan(angle_rad) - 
                   (gravity / (2 * initial_velocity**2 * math.cos(angle_rad)**2)) * x_trajectory**2)
    
    # Plotly를 사용한 그래프 생성
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('투사체 궤적', '높이 vs 시간', '수평거리 vs 시간', '속도 성분 vs 시간'),
        specs=[[{"colspan": 2}, None],
               [{"secondary_y": False}, {"secondary_y": False}]]
    )
    
    # 1. 궤적 그래프
    fig.add_trace(
        go.Scatter(x=x, y=y, mode='lines', name='궤적 (시간 기준)',
                  line=dict(color='blue', width=3)),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(x=x_trajectory, y=y_trajectory, mode='lines', name='궤적 (궤도방정식)',
                  line=dict(color='red', dash='dash', width=2)),
        row=1, col=1
    )
    
    # 최대 높이 점 표시
    max_height_time = initial_velocity * math.sin(angle_rad) / gravity
    max_height_x = initial_velocity * math.cos(angle_rad) * max_height_time
    
    fig.add_trace(
        go.Scatter(x=[max_height_x], y=[max_height], mode='markers+text',
                  name='최대 높이', marker=dict(color='green', size=10),
                  text=[f'최대높이: {max_height:.2f}m'], textposition='top center'),
        row=1, col=1
    )
    
    # 사거리 점 표시
    fig.add_trace(
        go.Scatter(x=[range_distance], y=[0], mode='markers+text',
                  name='사거리', marker=dict(color='orange', size=10),
                  text=[f'사거리: {range_distance:.2f}m'], textposition='top center'),
        row=1, col=1
    )
    
    # 2. 높이 vs 시간
    fig.add_trace(
        go.Scatter(x=t, y=y, mode='lines', name='높이',
                  line=dict(color='green')),
        row=2, col=1
    )
    
    # 3. 수평거리 vs 시간
    fig.add_trace(
        go.Scatter(x=t, y=x, mode='lines', name='수평거리',
                  line=dict(color='orange')),
        row=2, col=2
    )
    
    # 레이아웃 설정
    fig.update_layout(
        title=f'투사체 운동 분석 (u={initial_velocity}m/s, θ={angle_degrees}°)',
        height=800,
        showlegend=True
    )
    
    fig.update_xaxes(title_text="수평거리 (m)", row=1, col=1)
    fig.update_yaxes(title_text="높이 (m)", row=1, col=1)
    fig.update_xaxes(title_text="시간 (s)", row=2, col=1)
    fig.update_yaxes(title_text="높이 (m)", row=2, col=1)
    fig.update_xaxes(title_text="시간 (s)", row=2, col=2)
    fig.update_yaxes(title_text="수평거리 (m)", row=2, col=2)
    
    # 결과 정리
    results = f"""
    📊 **투사체 운동 계산 결과**
    
    **입력 조건:**
    - 초기 속도 (u): {initial_velocity} m/s
    - 발사각 (θ): {angle_degrees}°
    - 중력가속도 (g): {gravity} m/s²
    
    **계산된 값:**
    - 비행 시간 (T): {flight_time:.3f} 초
    - 사거리 (R): {range_distance:.3f} m
    - 최대 높이 (H): {max_height:.3f} m
    
    **사용된 공식:**
    - 위치: x = ut cos θ, y = ut sin θ - ½gt²
    - 궤도: y = x tan θ - g/(2u² cos² θ) × x²
    - 비행시간: T = 2u sin θ / g
    - 사거리: R = u² sin 2θ / g
    - 최대높이: H = u² sin² θ / (2g)
    """
    
    return fig, results

def create_projectile_ui():
    """Gradio UI 생성"""
    
    with gr.Blocks(title="투사체 운동 계산기", theme=gr.themes.Soft()) as demo:
        
        gr.Markdown("# 🚀 투사체 운동 계산기")
        gr.Markdown("투사체의 궤적을 계산하고 시각화합니다. 물리학의 투사체 운동 공식을 기반으로 합니다.")
        
        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown("## 📝 입력 파라미터")
                
                initial_velocity = gr.Slider(
                    minimum=1, maximum=100, value=20, step=1,
                    label="초기 속도 (m/s)",
                    info="투사체의 초기 속도를 입력하세요"
                )
                
                angle = gr.Slider(
                    minimum=1, maximum=89, value=45, step=1,
                    label="발사각 (도)",
                    info="수평면에 대한 발사각을 입력하세요"
                )
                
                gravity = gr.Slider(
                    minimum=1, maximum=20, value=9.81, step=0.1,
                    label="중력가속도 (m/s²)",
                    info="기본값은 지구의 중력가속도입니다"
                )
                
                calculate_btn = gr.Button("🔍 계산하기", variant="primary", size="lg")
                
                # 예시 버튼들
                gr.Markdown("### 📋 예시 설정")
                with gr.Row():
                    example1_btn = gr.Button("축구공 킥", size="sm")
                    example2_btn = gr.Button("대포알", size="sm")
                    example3_btn = gr.Button("농구 슛", size="sm")
            
            with gr.Column(scale=2):
                gr.Markdown("## 📈 결과")
                plot_output = gr.Plot(label="투사체 궤적 그래프")
                results_output = gr.Markdown()
        
        # 이벤트 핸들러
        calculate_btn.click(
            fn=calculate_projectile_motion,
            inputs=[initial_velocity, angle, gravity],
            outputs=[plot_output, results_output]
        )
        
        # 예시 설정 이벤트
        example1_btn.click(
            lambda: (15, 30, 9.81),
            outputs=[initial_velocity, angle, gravity]
        )
        
        example2_btn.click(
            lambda: (50, 45, 9.81),
            outputs=[initial_velocity, angle, gravity]
        )
        
        example3_btn.click(
            lambda: (8, 60, 9.81),
            outputs=[initial_velocity, angle, gravity]
        )
        
        # 페이지 로드시 기본 계산
        demo.load(
            fn=calculate_projectile_motion,
            inputs=[initial_velocity, angle, gravity],
            outputs=[plot_output, results_output]
        )
        
        gr.Markdown("""
        ---
        ### 📚 투사체 운동 공식 설명
        
        **위치 방정식:**
        - x = ut cos θ (수평 위치)
        - y = ut sin θ - ½gt² (수직 위치)
        
        **궤도 방정식:**
        - y = x tan θ - g/(2u² cos² θ) × x²
        
        **주요 계산값:**
        - 비행 시간: T = 2u sin θ / g
        - 사거리: R = u² sin 2θ / g  
        - 최대 높이: H = u² sin² θ / (2g)
        
        여기서 u는 초기속도, θ는 발사각, g는 중력가속도입니다.
        """)
    
    return demo

if __name__ == "__main__":
    # Gradio 앱 실행
    demo = create_projectile_ui()
    demo.launch(share=True, server_name="0.0.0.0", server_port=7860)
