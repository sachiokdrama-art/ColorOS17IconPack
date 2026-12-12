# ColorOS 17 Icon Pack
500 ikon bergaya ColorOS (squircle, gradasi lembut, glyph putih). Min Android 8.0 (API 26).

- Ikon: 25 glyph × 20 palet = 500 file di `app/src/main/res/drawable-nodpi`
- Mapping app: `tools/apps.csv` → `python3 tools/generate.py .`
- Aplikasi yang tidak ada di mapping otomatis dibungkus `iconback/iconmask/iconupon` (squircle seragam).
- Build otomatis lewat `.github/workflows/build.yml`; APK ada di tab Actions / Releases (tag `v1.0`).

## Menambah aplikasi (bank, e-wallet, dll)
1. Pasang APK, buka app, tekan **Salin daftar aplikasi**.
2. Di GitHub: buka `tools/apps.csv` → ikon pensil → tempel → Commit.
3. Tunggu Actions selesai, pasang APK baru. Glyph & warna dipilih otomatis (bank → dompet, dst).
