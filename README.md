# 고객 피드백 분석 대시보드

Streamlit을 사용한 고객 피드백 데이터 분석 및 시각화 웹 애플리케이션입니다.

## 🚀 주요 기능

- **텍스트 감성 분석**: 피드백 텍스트에서 긍정, 부정, 중립 감성 분류
- **키워드 추출**: 자주 언급되는 주요 키워드 추출 및 시각화
- **데이터 시각화**: 감성 분포, 키워드 빈도, 제품별 분석 등 다양한 차트 제공
- **데이터 업로드**: CSV 또는 Excel 파일 업로드 기능 지원
- **필터링**: 제품, 날짜, 평점별 데이터 필터링
- **데이터 다운로드**: 분석 결과를 CSV 파일로 다운로드

## 📋 데이터 형식

CSV 파일은 다음 컬럼을 포함해야 합니다:

- `date`: 피드백 날짜 (YYYY-MM-DD 형식)
- `product`: 제품명
- `feedback_text`: 피드백 텍스트
- `rating`: 평점 (1-5)
- `category`: 카테고리 (선택사항)

## 🛠️ 설치 및 실행

### 1. 저장소 클론
```bash
git clone <repository-url>
cd CFA
```

### 2. 가상환경 생성 (권장)
```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

### 3. 의존성 설치
```bash
pip install -r requirements.txt
```

### 4. 애플리케이션 실행
```bash
streamlit run app.py
```

### 5. 브라우저에서 확인
기본적으로 `http://localhost:8501`에서 애플리케이션에 접근할 수 있습니다.

## 📊 사용 방법

1. **데이터 업로드**: 사이드바에서 CSV 또는 Excel 파일을 업로드하거나 샘플 데이터를 사용
2. **필터링**: 제품, 날짜, 평점 범위로 데이터 필터링
3. **분석 결과 확인**: 
   - 감성 분석 결과 (파이 차트, 박스 플롯)
   - 주요 키워드 분석 (막대 차트)
   - 제품별 분석 (평점, 피드백 수)
   - 시간별 분석 (일별 피드백 수)
4. **데이터 다운로드**: 필터링된 데이터를 CSV로 다운로드

## 🔧 기술 스택

- **Frontend**: Streamlit
- **Backend**: Python
- **데이터 처리**: Pandas
- **시각화**: Plotly
- **파일 처리**: openpyxl (Excel 지원)

## 📁 프로젝트 구조

```
CFA/
├── app.py                 # 메인 Streamlit 애플리케이션
├── feedback-data.csv      # 샘플 피드백 데이터
├── requirements.txt       # Python 의존성
└── README.md             # 프로젝트 문서
```

## 🚀 Streamlit Cloud 배포

1. GitHub 저장소에 코드 업로드
2. [Streamlit Cloud](https://share.streamlit.io/)에서 새 앱 생성
3. 저장소 연결 및 `app.py` 파일 지정
4. `requirements.txt` 파일이 자동으로 인식됨

## 📝 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 🤝 기여

버그 리포트나 기능 제안은 이슈를 통해 알려주세요.

## 📞 문의

프로젝트에 대한 문의사항이 있으시면 언제든 연락주세요.

