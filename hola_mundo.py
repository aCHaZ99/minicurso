# Descargar SPY en velas diarias
df = yf.download(
    "SPY",
    period="10y",      # últimos 10 años
    interval="1d",     # diario
    auto_adjust=False,
    progress=False
)

# Guardar en CSV
df.to_csv("SPY_1D.csv")

print(df.tail())
print(f"\nFilas descargadas: {len(df)}")
