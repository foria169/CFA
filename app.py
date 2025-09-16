import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from collections import Counter
import re
from datetime import datetime
import io

# 페이지 설정
st.set_page_config(
    page_title="고객 피드백 분석",
    page_icon="📊",
    layout="wide"
)

# 제목
st.title("📊 고객 피드백 분석 대시보드")
st.markdown("---")

# 사이드바 - 파일 업로드
st.sidebar.header("📁 데이터 업로드")
uploaded_file = st.sidebar.file_uploader(
    "CSV 또는 Excel 파일을 업로드하세요",
    type=['csv', 'xlsx', 'xls']
)

# 샘플 데이터 로드 (파일이 업로드되지 않은 경우)
@st.cache_data
def load_sample_data():
    try:
        return pd.read_csv("feedback-data.csv")
    except:
        return None

# 데이터 로드
if uploaded_file is not None:
    if uploaded_file.name.endswith('.csv'):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)
    st.sidebar.success("파일이 성공적으로 업로드되었습니다!")
else:
    df = load_sample_data()
    if df is not None:
        st.sidebar.info("샘플 데이터를 사용하고 있습니다.")
    else:
        st.error("데이터를 로드할 수 없습니다. 파일을 업로드하거나 샘플 데이터를 확인해주세요.")
        st.stop()

# 데이터 전처리
if 'date' in df.columns:
    df['date'] = pd.to_datetime(df['date'])
if 'rating' in df.columns:
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

# 감성 분석 함수
def analyze_sentiment(text):
    positive_words = ['좋', '만족', '훌륭', '추천', '편리', '빠르', '선명', '유용', '안정', '강력']
    negative_words = ['나쁘', '불편', '느리', '어려', '비싸', '짧', '자주', '답답', '복잡', '무거']
    
    text_lower = str(text).lower()
    pos_count = sum(1 for word in positive_words if word in text_lower)
    neg_count = sum(1 for word in negative_words if word in text_lower)
    
    if pos_count > neg_count:
        return '긍정'
    elif neg_count > pos_count:
        return '부정'
    else:
        return '중립'

# 키워드 추출 함수
def extract_keywords(text, top_n=10):
    # 한글 키워드 추출
    korean_words = re.findall(r'[가-힣]+', str(text))
    # 2글자 이상의 단어만 추출
    keywords = [word for word in korean_words if len(word) >= 2]
    return Counter(keywords).most_common(top_n)

# 메인 컨텐츠
if df is not None:
    # 기본 정보
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("총 피드백 수", len(df))
    
    with col2:
        if 'rating' in df.columns:
            avg_rating = df['rating'].mean()
            st.metric("평균 평점", f"{avg_rating:.1f}")
        else:
            st.metric("평균 평점", "N/A")
    
    with col3:
        if 'product' in df.columns:
            unique_products = df['product'].nunique()
            st.metric("제품 수", unique_products)
        else:
            st.metric("제품 수", "N/A")
    
    with col4:
        if 'date' in df.columns:
            date_range = (df['date'].max() - df['date'].min()).days
            st.metric("분석 기간", f"{date_range}일")
        else:
            st.metric("분석 기간", "N/A")
    
    st.markdown("---")
    
    # 필터링 옵션
    st.subheader("🔍 필터링 옵션")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if 'product' in df.columns:
            selected_products = st.multiselect(
                "제품 선택",
                options=df['product'].unique(),
                default=df['product'].unique()
            )
            df_filtered = df[df['product'].isin(selected_products)]
        else:
            df_filtered = df
    
    with col2:
        if 'date' in df.columns:
            date_range = st.date_input(
                "날짜 범위",
                value=(df['date'].min().date(), df['date'].max().date()),
                min_value=df['date'].min().date(),
                max_value=df['date'].max().date()
            )
            if len(date_range) == 2:
                df_filtered = df_filtered[
                    (df_filtered['date'].dt.date >= date_range[0]) &
                    (df_filtered['date'].dt.date <= date_range[1])
                ]
    
    with col3:
        if 'rating' in df.columns:
            rating_range = st.slider(
                "평점 범위",
                min_value=float(df['rating'].min()),
                max_value=float(df['rating'].max()),
                value=(float(df['rating'].min()), float(df['rating'].max()))
            )
            df_filtered = df_filtered[
                (df_filtered['rating'] >= rating_range[0]) &
                (df_filtered['rating'] <= rating_range[1])
            ]
    
    st.markdown("---")
    
    # 감성 분석
    st.subheader("😊 감성 분석")
    
    if 'feedback_text' in df_filtered.columns:
        # 감성 분석 실행
        df_filtered['sentiment'] = df_filtered['feedback_text'].apply(analyze_sentiment)
        
        # 감성 분포 차트
        sentiment_counts = df_filtered['sentiment'].value_counts()
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig_sentiment = px.pie(
                values=sentiment_counts.values,
                names=sentiment_counts.index,
                title="감성 분포",
                color_discrete_map={'긍정': '#2E8B57', '부정': '#DC143C', '중립': '#FFD700'}
            )
            st.plotly_chart(fig_sentiment, use_container_width=True)
        
        with col2:
            # 감성별 평점 분포
            if 'rating' in df_filtered.columns:
                fig_rating = px.box(
                    df_filtered,
                    x='sentiment',
                    y='rating',
                    title="감성별 평점 분포",
                    color='sentiment',
                    color_discrete_map={'긍정': '#2E8B57', '부정': '#DC143C', '중립': '#FFD700'}
                )
                st.plotly_chart(fig_rating, use_container_width=True)
    
    # 키워드 분석
    st.subheader("🔑 주요 키워드 분석")
    
    if 'feedback_text' in df_filtered.columns:
        # 전체 텍스트에서 키워드 추출
        all_text = ' '.join(df_filtered['feedback_text'].astype(str))
        keywords = extract_keywords(all_text, 20)
        
        if keywords:
            # 키워드 빈도 차트
            keywords_df = pd.DataFrame(keywords, columns=['키워드', '빈도'])
            
            fig_keywords = px.bar(
                keywords_df.head(15),
                x='빈도',
                y='키워드',
                orientation='h',
                title="상위 15개 키워드",
                color='빈도',
                color_continuous_scale='Viridis'
            )
            fig_keywords.update_layout(yaxis={'categoryorder': 'total ascending'})
            st.plotly_chart(fig_keywords, use_container_width=True)
    
    # 제품별 분석
    if 'product' in df_filtered.columns:
        st.subheader("📱 제품별 분석")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # 제품별 평점
            if 'rating' in df_filtered.columns:
                product_rating = df_filtered.groupby('product')['rating'].mean().sort_values(ascending=False)
                fig_product_rating = px.bar(
                    x=product_rating.index,
                    y=product_rating.values,
                    title="제품별 평균 평점",
                    labels={'x': '제품', 'y': '평균 평점'}
                )
                fig_product_rating.update_layout(xaxis_tickangle=-45)
                st.plotly_chart(fig_product_rating, use_container_width=True)
        
        with col2:
            # 제품별 피드백 수
            product_counts = df_filtered['product'].value_counts()
            fig_product_counts = px.pie(
                values=product_counts.values,
                names=product_counts.index,
                title="제품별 피드백 수"
            )
            st.plotly_chart(fig_product_counts, use_container_width=True)
    
    # 시간별 분석
    if 'date' in df_filtered.columns:
        st.subheader("📅 시간별 분석")
        
        # 일별 피드백 수
        daily_counts = df_filtered.groupby(df_filtered['date'].dt.date).size()
        fig_daily = px.line(
            x=daily_counts.index,
            y=daily_counts.values,
            title="일별 피드백 수",
            labels={'x': '날짜', 'y': '피드백 수'}
        )
        st.plotly_chart(fig_daily, use_container_width=True)
    
    # 원본 데이터 표시
    st.subheader("📋 원본 데이터")
    st.dataframe(df_filtered, use_container_width=True)
    
    # 데이터 다운로드
    csv = df_filtered.to_csv(index=False, encoding='utf-8-sig')
    st.download_button(
        label="📥 필터링된 데이터 다운로드 (CSV)",
        data=csv,
        file_name=f"filtered_feedback_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
        mime="text/csv"
    )

else:
    st.error("데이터를 로드할 수 없습니다.")

