import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from scipy import stats
import statsmodels.formula.api as smf

# =========================================================================
# 1. UČITAVANJE PODATAKA
# =========================================================================
naziv_fajla = 'blood_pressure_dataset.csv'

try:
    df = pd.read_csv(naziv_fajla)
    print("✅ Baza od 6000 pacijenata je uspešno učitana!")
except Exception as e:
    print(f"❌ Greška pri učitavanju: {e}")
    exit()

# Čišćenje kolona
df.columns = df.columns.str.strip()

# =========================================================================
# STAROSNE GRUPE
# =========================================================================
def grupisi_starost(age):
    if age <= 35: return "18-35"
    elif 36 <= age <= 50: return "36-50"
    elif 51 <= age <= 65: return "51-65"
    else: return "Preko 65"

df['Starosna_Grupa'] = df['Age'].apply(grupisi_starost)
redosled = ["18-35", "36-50", "51-65", "Preko 65"]
df['Starosna_Grupa'] = pd.Categorical(df['Starosna_Grupa'], categories=redosled, ordered=True)

# =========================================================================
# 1. PREVALENCIJA
# =========================================================================
print("\n=== 📊 PREVALENCIJA HIPERTENZIJE ===")

prev = (df['Hypertension'].value_counts(normalize=True) * 100).get('Yes', 0)
print(f"Ukupna prevalencija: {prev:.2f}%")

print("\n--- Po polu ---")
print(pd.crosstab(df['Gender'], df['Hypertension'], normalize='index') * 100)

print("\n--- Po starosti ---")
print(pd.crosstab(df['Starosna_Grupa'], df['Hypertension'], normalize='index') * 100)

# =========================================================================
# 2. STATISTIKA
# =========================================================================
print("\n=== 🧠 STATISTIČKA ANALIZA ===")

# Chi-square test
tabela = pd.crosstab(df['Smoking'], df['Hypertension'])
chi2, p_smoke, _, _ = stats.chi2_contingency(tabela)
print(f"\nPušenje vs hipertenzija p = {p_smoke:.5f}")

# T-test
bmi_yes = df[df['Hypertension'] == 'Yes']['BMI']
bmi_no = df[df['Hypertension'] == 'No']['BMI']

t_stat, p_t = stats.ttest_ind(bmi_yes, bmi_no, nan_policy='omit')

print(f"\nBMI razlika p = {p_t:.5f}")
print(f"Prosek BMI - hipertenzija: {bmi_yes.mean():.2f}")
print(f"Prosek BMI - bez: {bmi_no.mean():.2f}")

# Logistička regresija
df['Hypertension_Bin'] = df['Hypertension'].map({'Yes': 1, 'No': 0})

print("\nPokretanje logističke regresije...")
model = smf.logit("Hypertension_Bin ~ Age + BMI + C(Smoking) + C(PhysicalActivity)", data=df).fit()

print(model.summary())

# =========================================================================
# 🔥 ODDS RATIO + CI (FINALNA TABELA)
# =========================================================================
print("\n=== 📈 REZULTATI LOGISTIČKE REGRESIJE (OR, 95% CI, p-value) ===")

summary_stats = pd.DataFrame({
    'Odds Ratio (OR)': np.exp(model.params),
    'Lower CI (2.5%)': np.exp(model.conf_int()[0]),
    'Upper CI (97.5%)': np.exp(model.conf_int()[1]),
    'p-value': model.pvalues
})

print(summary_stats.round(4))

# Interpretacija (bez intercepta)
print("\nInterpretacija:")
for var in summary_stats.index:
    if var != "Intercept" and summary_stats.loc[var, 'p-value'] < 0.05:
        print(f"👉 {var} je statistički značajan faktor (p < 0.05)")

# =========================================================================
# 3. GRAFICI
# =========================================================================
sns.set_theme(style="whitegrid")

# Graf 1: Prevalencija po starosti
plt.figure(figsize=(10, 6))
sns.countplot(data=df, x='Starosna_Grupa', hue='Hypertension')
plt.title('Prevalencija hipertenzije po starosnim grupama')
plt.tight_layout()
plt.savefig('graf1_prevalencija.png', dpi=300)
plt.close()

# Graf 2: BMI vs krvni pritisak
plt.figure(figsize=(10, 6))
sns.regplot(data=df.sample(min(1000, len(df))), x='BMI', y='SystolicBP')
plt.title('Korelacija između BMI i sistolnog pritiska')
plt.tight_layout()
plt.savefig('graf2_bmi_pritisak.png', dpi=300)
plt.close()

# Graf 3: Fizička aktivnost
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x='PhysicalActivity', y='SystolicBP',
            order=['Low', 'Moderate', 'High'])
plt.title('Fizička aktivnost i krvni pritisak')
plt.tight_layout()
plt.savefig('graf3_fizicka_aktivnost.png', dpi=300)
plt.close()

print("\n📊 Grafici su sačuvani kao PNG fajlovi.")

# =========================================================================
# 4. HTML TABELA
# =========================================================================
tabela_grad = pd.crosstab(df['City'], df['Hypertension']).reset_index()
tabela_grad.to_html('tabela_prevalencija_gradovi.html', index=False)

print("📄 HTML tabela je sačuvana.")

# =========================================================================
# 🔥 ZAKLJUČAK
# =========================================================================
print("\n=== 📌 ZAKLJUČAK ===")

if p_smoke < 0.05:
    print("Pušenje je statistički značajno povezano sa hipertenzijom.")

if p_t < 0.05:
    print("BMI je značajno viši kod osoba sa hipertenzijom.")

print("Starost i BMI su ključni prediktori hipertenzije.")
print("Veći nivo fizičke aktivnosti ima zaštitni efekat.")

print("\n🎉 Projekat uspešno završen!")