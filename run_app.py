"""
투사체 운동 계산기 실행 스크립트

이 스크립트는 Gradio 웹 인터페이스를 통해 투사체 운동을 시각화합니다.
물리학의 투사체 운동 공식을 기반으로 궤적, 비행시간, 사거리, 최대높이를 계산합니다.

사용법:
python run_app.py

웹 브라우저에서 자동으로 열리며, 다음 주소에서도 접근 가능합니다:
http://localhost:7860
"""

from projectile_motion import create_projectile_ui

def main():
    print("🚀 투사체 운동 계산기를 시작합니다...")
    print("📊 물리학 공식을 기반으로 투사체 궤적을 시각화합니다.")
    print("🌐 웹 브라우저에서 인터페이스가 열립니다.")
    print("-" * 50)
    
    # Gradio 앱 생성 및 실행
    demo = create_projectile_ui()
    
    # 로컬에서 실행
    demo.launch(
        share=False,           # 외부 공유 링크 생성 안함
        server_name="127.0.0.1",  # 로컬호스트만
        server_port=7860,      # 포트 번호
        inbrowser=True,        # 자동으로 브라우저 열기
        show_error=True        # 에러 표시
    )

if __name__ == "__main__":
    main()
