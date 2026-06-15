import pandas as pd

naziv_fajla = 'blood_pressure_dataset.csv'

try:
    # Čitamo samo prva dva reda da vidimo strukturu
    df = pd.read_csv(naziv_fajla, nrows=2)
    print("\n🔍 --- SKENIRANJE USPEŠNO! --- 🔍")
    print("\n1. Tačni nazivi tvojih kolona u fajlu su:")
    print(df.columns.tolist())
    print("\n2. Kako izgledaju podaci u prvom redu:")
    print(df.iloc[0].to_dict())
except Exception as e:
    print(f"\n❌ Greška pri čitanju fajla: {e}")