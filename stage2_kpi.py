import pandas as pd
import os

def read_summary(file_path: str) -> pd.DataFrame:
    print("1. [Aşama 2] Özet rapor dosyası okunuyor...")
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} bulunamadı! 1. Aşama çalışmamış olabilir.")
    return pd.read_csv(file_path)

def generate_kpis(df: pd.DataFrame) -> pd.DataFrame:
    print("2. [Aşama 2] Üst düzey KPI'lar ve karar segmentleri hesaplanıyor...")
    
    # VIP Segment kuralı: Ortalama bilet ücreti 50'den büyükse VIP
    df["VIP_Segment"] = df["Ortalama_Ucret"].apply(lambda x: "EVET" if x > 50 else "HAYIR")
    
    # Risk Durumu: Hayatta kalma oranı %30'un altındaysa YÜKSEK RISK
    df["Risk_Durumu"] = df["Hayatta_Kalma_Orani"].apply(lambda x: "YÜKSEK RİSK" if x < 0.30 else "NORMAL")
    
    return df

def save_kpi_mart(df: pd.DataFrame, output_path: str) -> None:
    print(f"3. [Aşama 2] KPI Mart tablosu {output_path} olarak kaydediliyor...")
    df.to_csv(output_path, index=False)

if __name__ == "__main__":
    INPUT_FILE = "ozet_rapor.csv"
    OUTPUT_FILE = "kpi_mart.csv"
    
    summary_df = read_summary(INPUT_FILE)
    kpi_df = generate_kpis(summary_df)
    save_kpi_mart(kpi_df, OUTPUT_FILE)
    print("✨ 2. Aşama (KPI Mart) Başarıyla Tamamlandı!")
