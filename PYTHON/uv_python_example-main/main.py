import pandas as pd
import sys

def main():
    # 파이썬 버전 출력
    print(f"파이썬 버전: {sys.version}")
    
    # 샘플 DataFrame 생성
    df = pd.DataFrame({
        'fruit': ['사과', '바나나', '오렌지'],
        'weight_g': [120, 150, 180],
        'price': [1500, 2000, 2500]
    })
    # 기본 정보 출력
    print("\n기본 DataFrame:")
    print(df)
    
    # 기술 통계량 출력
    print("\n기술 통계량:")
    print(df.describe())
    
    # 과일별 가격 분석
    print("\n과일별 kg당 가격:")
    df['price_per_kg'] = (df['price'] / df['weight_g'] * 1000).round(2)
    print(df[['fruit', 'price_per_kg']])

if __name__ == "__main__":
    main()
