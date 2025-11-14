# 재고 관리 시스템 (Inventory Management System)

이 애플리케이션은 제품의 재고를 관리하고, 소요량 대비 재고 부족분을 파악할 수 있는 웹 애플리케이션입니다.

## 기능

- 제품 정보 입력 (품명, 소요량, 재고량)
- 재고 상태 확인 (소요량 > 재고량인 항목 표시)
- 부족분 자동 계산
- 반응형 웹 디자인

## 설치 방법

1. 저장소를 클론합니다:
   ```bash
   git clone https://github.com/yourusername/inventory-management.git
   cd inventory-management
   ```

2. 가상 환경을 생성하고 활성화합니다 (권장):
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   # 또는
   source venv/bin/activate  # macOS/Linux
   ```

3. 필요한 패키지를 설치합니다:
   ```bash
   pip install -r requirements.txt
   ```

4. 애플리케이션을 실행합니다:
   ```bash
   python app.py
   ```

5. 웹 브라우저에서 [http://127.0.0.1:5000](http://127.0.0.1:5000)에 접속합니다.

## 사용 방법

1. 메인 페이지에서 제품 정보(품명, 소요량, 재고량)를 입력하고 "저장하기" 버튼을 클릭합니다.
2. "재고 파악하기" 버튼을 클릭하여 재고가 부족한 제품 목록을 확인합니다.
3. 재고 부족 시 빨간색으로 부족분이 표시됩니다.

## 배포하기 (Railway)

1. GitHub에 저장소를 푸시합니다.
2. [Railway.app](https://railway.app)에 접속하여 로그인합니다.
3. "New Project" → "Deploy from GitHub repo"를 선택합니다.
4. 저장소를 선택하고 배포합니다.
5. 필요한 환경 변수를 설정합니다:
   - `FLASK_DEBUG`: `false` (프로덕션 환경)
   - `SECRET_KEY`: 임의의 시크릿 키

## 기술 스택

- Backend: Python, Flask
- Database: SQLite (개발), PostgreSQL (프로덕션)
- Frontend: HTML5, CSS3, Bootstrap 5
- Deployment: Railway

## 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.
