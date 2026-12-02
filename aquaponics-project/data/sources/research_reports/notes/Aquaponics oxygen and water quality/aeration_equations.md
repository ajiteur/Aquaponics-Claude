# Aeration energy model: verified equations and coefficients

Research date: 2026-12-02. Every value below was read in a source opened during this session, unless it is marked as a gap. PDF text extraction garbled some equations. Where that happened, the note says so. Nothing here is canon. These are candidate inputs that need user review before any are promoted to `data/knowledge/**`.

## Q1. DO saturation in fresh water (Benson & Krause) and pressure/vapour correction

### Takeaway
USGS Office of Water Quality Technical Memorandum 2011.03 adopts the Benson & Krause (1980, 1984) equations. It gives full coefficients for temperature, salinity, pressure, the non-ideal-gas term θ_o and water vapour pressure u. Coded from those coefficients, the equations give 9.0924, 8.2635 and 7.5588 mg/L at 20, 25 and 30 °C at 1 atm. These match the published YSI solubility table (9.09, 8.26, 7.56 mg/L) to two decimals.

### Cited Findings
- Overall form: DO = DO_o × F_S × F_P (memo Eq. 1). DO_o is mg/L at zero salinity and 1 atm. — [USGS OWQ Tech Memo 2011.03 (official)](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Temperature term (Eq. 7), with T in kelvin (T = t °C + 273.15): ln(DO_o) = −139.34411 + 1.575701×10^5/T − 6.642308×10^7/T^2 + 1.243800×10^10/T^3 − 8.621949×10^11/T^4. — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Salinity factor (Eq. 8), with S in ‰ and T in kelvin: F_S = exp[−S × (0.017674 − 10.754/T + 2140.7/T^2)]. For fresh water, S = 0 and F_S = 1. — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Pressure factor (Eq. 9), with P = barometric pressure in atm and u = water vapour pressure in atm: F_P = [(P − u)(1 − θ_o·P)] / [(1 − u)(1 − θ_o)]. — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Non-ideal-gas coefficient (Eq. 10), with t in °C: θ_o = 0.000975 − 1.426×10^-5·t + 6.436×10^-8·t^2. — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Water vapour pressure (Eq. 11), with T in kelvin and u in atm: u = exp(11.8571 − 3840.70/T − 216961/T^2). — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Primary citations, as listed in the memo:
  - Benson, B.B. and Krause, D. Jr. (1980). Limnology & Oceanography 25(4):662–671 (freshwater oxygen; source of Eqs. 7 and 9–11).
  - Benson & Krause (1984). Limnology & Oceanography 29(3):620–632 (adds the salinity and pressure adjustments).
  - — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Accuracy stated in the memo: the polynomial fit differs from the Benson–Krause thermodynamic values by at most about 0.001 mg/L. Weiss (1970) and Benson–Krause differ by up to 0.03 mg/L in fresh water at sea level. — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- The memo gives no numeric check-value table, only figures. — [USGS Memo 2011.03](https://water.usgs.gov/water-resources/memos/documents/WQ.2011.03.pdf)
- Independent table: freshwater solubility in water exposed to water-saturated air at 760 mm Hg is 9.09 mg/L at 20.0 °C, 8.26 at 25.0 °C and 7.56 at 30.0 °C. The table does not name the equation it was built from, and its column header was garbled in extraction. The zero-salinity column was identified by its position. — [YSI DO Oxygen Solubility Table, XA00055 (grey/commercial)](https://www.ysi.com/File%20Library/Documents/Technical%20Notes/DO-Oxygen-Solubility-Table.pdf)
- USGS publishes DOTABLES software that implements these equations. It was not opened for values. — [USGS DOTABLES](https://water.usgs.gov/software/DOTABLES)

### Inferences
- These check values are my own calculation from the memo's coefficients (Python, double precision). Corroboration: they match YSI to two decimals.
  - 20 °C: 9.0924 mg/L
  - 25 °C: 8.2635 mg/L
  - 30 °C: 7.5588 mg/L
  - Code tests can assert agreement within 0.005 mg/L of 9.09 / 8.26 / 7.56.
- Pressure test case (my own calculation): at 25 °C and P = 0.9 atm, u = 0.031262 atm, θ_o = 0.00065872, F_P = 0.89683 and DO = 7.4109 mg/L.
- Convert mm Hg to atm as P_atm = P_mmHg / 760. This is a unit definition, not taken from the memo.
- Altitude-to-pressure conversion was not in the memo. If the code needs it, it must come from a separate source.

### Gaps
- APHA Standard Methods 4500-O was not opened (paywalled). Its table values are not verified here.
- The original Benson & Krause (1984) paper was not opened directly. The coefficients are as transcribed by USGS, which is an authoritative secondary source.
- No sourced barometric-pressure-vs-altitude equation was found.

## Q2. Field correction for aerator oxygen transfer (SOTR → field OTR), θ value

### Takeaway
θ = 1.024 for clean water was verified in a peer-reviewed aquaculture paper. That paper cites ASCE (2007) and Shelton & Boyd (1983). The full field-correction formula with α, β and Cs/Cs20 was not found in any opened source with readable text. It remains a gap needing verification.

### Cited Findings
- KLa temperature correction: KLa20 = (KLa)_T / θ^(T−20). The paper states θ "is 1.024 for clean water" and cites:
  - ASCE (2007), *Standard Measurement of Oxygen Transfer in Clean Water* (ASCE/EWRI 2-06)
  - Shelton & Boyd (1983), "Correction factors for calculating oxygen-transfer rates for pond aerators"
  - Jiang & Stenstrom (2012)
  - — [Roy et al. 2024, Heliyon 10(5):e26367, doi:10.1016/j.heliyon.2024.e26367 (peer-reviewed)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10907533/)
- SOTR = KLa20 × (Cs20 − C0) × V, with C0 = 0 (a 10^-3 factor converts g to kg). SAE (kg O2/kWh) = SOTR / P, with P in kW. — [Roy et al. 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC10907533/)
- Standard conditions are 20 °C, 1 atm, zero salinity and zero DO.
  - α is defined as "the reduction in transfer rate caused by impurities in the wastewater".
  - β is defined as the reduction "caused by the increased salinity".
  - F (fouling factor) is the ratio of new-diffuser SOTE to used-diffuser SOTE.
  - The field-correction equation itself was garbled in the PDF text and could not be read.
  - — [Stenstrom & Rosso 2010, "Aeration", UCLA/UCI (university notes)](https://www.seas.ucla.edu/stenstro/Aeration.pdf)
- Boyd (2015) states that "an equation is available for estimating the oxygen-transfer rate of aerators under actual culture conditions" but does not print it. It also says the actual oxygen-transfer rate is 40 to 60 percent of the SAE. — [Boyd 2015, Global Seafood Alliance Advocate (extension/trade)](https://www.globalseafood.org/advocate/efficiency-of-mechanical-aeration/)
- The gas-transfer basis is dC/dt = KL(A/V)(Cs − Cm). SRAC 3700 gives no SOTR-to-field conversion. — [Tucker 2005, SRAC Publication 3700 "Pond Aeration" (official/extension)](https://srac.tamu.edu/fact-sheets/serve/292)

### Inferences
- The standard working form is OTR_field = SOTR × α × θ^(T−20) × (β·Cs_T,P − C)/Cs20. It is consistent with the definitions above: θ = 1.024, standard conditions at 20 °C, and Cs20 from Q1 = 9.09 mg/L. However, I did not see the complete expression printed in any opened source, so treat it as unverified.
- For fresh water, β should be near 1, but no source value was opened.

### Gaps
- The exact printed equation from ASCE 2-06, EPA/625/1-89/023, Boyd 1998 (Aquacultural Engineering 18:9–40) or Boyd & Tucker was not opened. ASCE is paywalled. The EPA archive link returned only a viewer wrapper.
- No sourced α values were found for aquaculture or aquaponics water with diffusers.
- No sourced β value for fresh water was found.
- No sourced fouling factor F was found.

## Q3. SAE / SOTE of diffused-air systems, especially shallow tanks

### Takeaway
Boyd (1998), as tabulated by USDA-NRCS, gives diffused-air SAE as an average of 1.5 lb O2/hp·h (range 1.1–2.0). SRAC 3700 gives about 1–3 lb O2/hp·h for diffusers at 3–4 ft depth. Both sources note that shallow diffusers are inefficient. No sourced SAE was found for airstones in aquaponic tanks under 1.5 m.

### Cited Findings
- Table 1, attributed to Boyd (1998), SAE in lb O2/hp·h:
  - Diffused air: average 1.5 (range 1.1–2.0)
  - Vertical pump: 2.3 (1.1–3.0)
  - Pump sprayer: 2.1 (1.5–3.1)
  - Propeller-aspirator pump: 2.6 (2.1–3.0)
  - Paddlewheel: 3.6 (1.8–4.9)
  - The note also states: "The efficiency of diffused-air systems is primarily a function of bubble size and diffuser depth."
  - — [Oakes, Gullett & Bobowick, USDA-NRCS Agricultural Engineering Technical Note AEN-3, July 2011 (official)](https://uapb.edu/wp-content/uploads/2023/07/NRCS-AEN-3-Aeration-of-Ponds-Used-in-Aquaculture.pdf)
- SRAC 3700 quotes, depth and paddlewheel values:
  - "At diffuser depths of about 3 to 4 feet, SAE values of most diffusers are about 1 to 3 pounds O2/hp⋅hour."
  - Fine-bubble diffusers in deep water can exceed 15 lb O2/hp·h.
  - In shallow ponds, bubbles reach the surface too quickly for efficient transfer.
  - Optimised electric paddlewheels reach 4.5–5.5 lb O2/hp·h.
  - The sheet's conversion factor is 1 lb O2/hp·h ≈ 0.61 kg O2/kWh.
  - — [Tucker 2005, SRAC 3700](https://srac.tamu.edu/fact-sheets/serve/292)
- Clean-water SAE (kg O2/kWh) in wastewater practice:
  - Coarse bubble: 0.6–1.5
  - Fine pore: 3.6–4.8
  - Low-speed surface aerator: 1.5–2.1
  - High-speed surface aerator: 0.9–1.3
  - — [Stenstrom & Rosso 2010](https://www.seas.ucla.edu/stenstro/Aeration.pdf)
- SOTE per metre of submergence:
  - Fine pore, full floor coverage: about 6–7.5 % SOTE/m in clean water (text also cites 3–4 %/m; its basis is ambiguous in the extraction).
  - Coarse bubble, full floor coverage: up to about 3 %/m.
  - Spiral roll: as low as about 1 %/m.
  - — [Stenstrom & Rosso 2010](https://www.seas.ucla.edu/stenstro/Aeration.pdf)
- Boyd and Ahmad (1987, Auburn) found that top-rated electric paddlewheels had the highest SAE, 4.2–4.8 lb O2/hp·h. The page gives no diffused-air SAE. — [Wynne, Kentucky State Univ. extension, "Aerator Efficiency"](https://aquaculture.o2.boa.ca.uky.edu/sites/aquaculture.ca.uky.edu/files/aerator-efficiency.pdf)

### Inferences
- Converted with SRAC's factor of 0.61, Boyd's diffused-air range of 1.1–2.0 lb O2/hp·h is about 0.67–1.22 kg O2/kWh (average about 0.92). This conversion is my arithmetic.
- The diffused-air values are for ponds about 1 m deep or more. Tanks shallower than 1.5 m sit at the low end, because SOTE scales roughly with submergence (per Stenstrom & Rosso's %/m framing).

### Gaps
- Boyd & Ahmad (1987) diffused-air SAE was not found.
- Boyd 1998 (Aquacultural Engineering 18:9–40) was not opened directly. Its values come through NRCS.
- No sourced SAE or SOTE was found for airstones in tanks under 1.5 m deep.

## Q4. Adiabatic blower power equation and blower efficiency

### Takeaway
The Metcalf & Eddy / EPA form P = wRT1/(C·n·e)·[(p2/p1)^0.283 − 1] was not found in any opened source. Only the generic isentropic form and blower-efficiency ranges were verified.

### Cited Findings
- Isentropic fan/compressor power: Ps = [γ/(γ−1)]·p1·Q1·[(p2/p1)^((γ−1)/γ) − 1], with γ = 1.4 for air (exponent ≈ 0.286). Shaft power = Ps/η_s, and overall efficiency η_o = η_s × η_motor. — [McGraw-Hill Higher Ed, Chapter 6 "Fans and Blowers" solutions (textbook)](https://highered.mheducation.com/sites/dl/free/9353161150/1114223/SM_Chapter_6.pdf)
- Typical blower efficiencies (WEF Table 1):
  - Positive displacement (rotary lobe): 45–65 %
  - Multistage centrifugal: 55–70 %
  - Single-stage integrally geared: 70–78 %
  - High-speed turbo: 65–75 %
  - Rotary lobe blowers are "common at smaller facilities".
  - — [WEF WSEC-2017-FS-025, "Liquid Stream Fundamentals: Blowers" (professional body)](https://www.wef.org/globalassets/assets-wef/direct-download-library/public/03---resources/wsec-2017-fs-025-mrrdc-lsf-blowers_final.pdf)
- A simple form, hp = Q(cfm) × Pw (in. water gauge) / (6356 × efficiency), is printed with no original source and no temperature or density compensation. — [Engineers Edge (grey)](https://engineersedge.com/motors/fans_blower_horsepower_equation.htm)

### Inferences
- The requested form, with exponent 0.283 and constants such as R = 8.314 and C = 29.7, could not be confirmed in any opened source. Recalled constants are excluded on purpose.
- The isentropic form above is a verified alternative that can be implemented.

### Gaps
- The Metcalf & Eddy / EPA 625/1-89/023 equation and its constants are unverified.
- No efficiency data were found for small aquaculture linear-diaphragm or regenerative blowers.

## Q5. Oxygen content of air

### Takeaway
Only the volumetric composition (about 21 % O2) was verified. No opened source gave kg O2 per m³ of air.

### Cited Findings
- Air is about 21 % oxygen, 78 % nitrogen and 0.9 % argon. — [USDA-NRCS AEN-3 (official)](https://uapb.edu/wp-content/uploads/2023/07/NRCS-AEN-3-Aeration-of-Ponds-Used-in-Aquaculture.pdf)

### Inferences
- None drawn. A mass-per-volume figure needs a source that states the reference temperature and pressure.

### Gaps
- No opened source gave kg O2/m³ of air or a mass fraction (the brief's 0.279–0.30 range, or 23.2 % by weight). This is unverified.
