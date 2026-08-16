import pandas as pd
import ssl
import os

ssl._create_default_https_context = ssl._create_unverified_context

def extract_data(source_path: str) -> pd.DataFrame:
    print("1. [Aşama 1] Veri kaynaktan çekiliyor...")
    return pd.read_csv(source_path)

def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    print("2. [Aşama 1] Yeni kolonlar ekleniyor (Yaş ve Hayatta Kalma)...")
    summary = (
        df.groupby(["Pclass", "Sex"])
        .agg(
            Toplam_Yolcu=("PassengerId", "count"),
            Ortalama_Ucret=("Fare", "mean"),
            Ortalama_Yas=("Age", "mean"),
            Hayatta_Kalma_Orani=("Survived", "mean")
        )
        .reset_index()
    )
    summary["Ortalama_Ucret"] = summary["Ortalama_Ucret"].round(2)
    summary["Ortalama_Yas"] = summary["Ortalama_Yas"].round(1)
    summary["Hayatta_Kalma_Orani"] = summary["Hayatta_Kalma_Orani"].round(2)
    return summary

def load_data(df: pd.DataFrame, target_path: str) -> None:
    print(f"3. [Aşama 1] Sonuç {target_path} dosyasına yazılıyor...")
    df.to_csv(target_path, index=False)

if __name__ == "__main__":
    DATA_URL = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
    OUTPUT_PATH = "ozet_rapor.csv"
    
    raw_df = extract_data(DATA_URL)
    clean_df = transform_data(raw_df)
    load_data(clean_df, OUTPUT_PATH)
    print("✨ 1. Aşama Başarıyla Tamamlandı!")
