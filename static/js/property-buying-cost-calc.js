/**
 * Spain property buying cost calculator (ITP / IVA+AJD / IGIC+AJD + fees).
 *
 * ES-module port of dsinvestments/app/src/property-buying-cost/calculation.js
 * + app/src/data/itp.js. Logic is IDENTICAL to the source; regional rates are
 * copied verbatim from app/src/data/spain-tax-data.json (iva_rate=10).
 *
 * Rate notes (all current, no transition dates — removed 2026-09-16):
 * - pais_vasco 4% flat residential (Alava NF 11/2003 art.43,
 *   Bizkaia NF 1/2011 art.13, Gipuzkoa NF 18/1987 art.11;
 *   7% applies only to non-residential).
 * - cantabria marginal 7% to EUR 300k / 9% on excess,
 *   vivienda habitual rate (Ley Cantabria 5/2026, BOE-A-2026-10431).
 * - ceuta/melilla effective 3% ITP / 0.25% AJD: nominal 6% / 0.5%
 *   with mandatory 50% rebate (art.57 bis RDLeg 1/1993).
 * - ceuta/melilla charge IPSI instead of IVA (Ley 8/1991 art.3). New homes:
 *   Ceuta 0.5% (Ordenanza IPSI art.33.tres.a, BOCCE extra 16, 8 May 2025);
 *   Melilla 4% (Ordenanza IPSI, BOME-B-2021-5857; 0.5% only for VPO).
 */

export const MIN_PRICE = 10000

export const IVA_RATE = 10.0

export const REGIONS = [
  { id: 'andalucia', itp_standard: 7.0, ajd_standard: 1.2, igic_rate: null },
  { id: 'aragon', itp_standard: 8.0, itp_brackets: [
    { upTo: 400000, rate: 8.0 }, { upTo: 450000, rate: 8.5 },
    { upTo: 500000, rate: 9.0 }, { upTo: 750000, rate: 9.5 },
    { upTo: null, rate: 10.0 },
  ], ajd_standard: 1.5, igic_rate: null },
  { id: 'asturias', itp_standard: 8.0, itp_brackets: [
    { upTo: 300000, rate: 8.0 }, { upTo: 500000, rate: 9.0 },
    { upTo: null, rate: 10.0 },
  ], ajd_standard: 1.2, igic_rate: null },
  { id: 'baleares', itp_standard: 8.0, itp_brackets: [
    { upTo: 400000, rate: 8.0 }, { upTo: 600000, rate: 9.0 },
    { upTo: 1000000, rate: 10.0 }, { upTo: 2000000, rate: 12.0 },
    { upTo: null, rate: 13.0 },
  ], ajd_standard: 1.5, igic_rate: null },
  { id: 'canarias', itp_standard: 6.5, ajd_standard: 0.75, igic_rate: 7.0 },
  { id: 'cantabria', itp_standard: 7.0, itp_brackets: [
    { upTo: 300000, rate: 7.0 }, { upTo: null, rate: 9.0 },
    // vivienda habitual rate (Ley Cantabria 5/2026, BOE-A-2026-10431)
  ], ajd_standard: 1.5, igic_rate: null },
  { id: 'castilla_la_mancha', itp_standard: 9.0, ajd_standard: 1.5, igic_rate: null },
  { id: 'castilla_leon', itp_standard: 8.0, itp_brackets: [
    { upTo: 250000, rate: 8.0 }, { upTo: null, rate: 10.0 },
  ], ajd_standard: 1.5, igic_rate: null },
  { id: 'catalunya', itp_standard: 10.0, itp_brackets: [
    { upTo: 600000, rate: 10.0 }, { upTo: 900000, rate: 11.0 },
    { upTo: 1500000, rate: 12.0 }, { upTo: null, rate: 13.0 },
  ], ajd_standard: 1.5, igic_rate: null },
  { id: 'comunidad_valenciana', itp_standard: 9.0, itp_brackets: [
    { upTo: 1000000, rate: 9.0 }, { upTo: null, rate: 11.0 },
  ], ajd_standard: 1.4, igic_rate: null },
  // nominal 6% / 0.5% with mandatory 50% rebate (art.57 bis RDLeg 1/1993)
  { id: 'ceuta', itp_standard: 3.0, ajd_standard: 0.25, igic_rate: null, ipsi_rate: 0.5 },
  { id: 'extremadura', itp_standard: 8.0, itp_brackets: [
    { upTo: 360000, rate: 8.0 }, { upTo: 600000, rate: 10.0 },
    { upTo: null, rate: 11.0 },
  ], ajd_standard: 1.5, igic_rate: null },
  { id: 'galicia', itp_standard: 8.0, ajd_standard: 1.5, igic_rate: null },
  { id: 'madrid', itp_standard: 6.0, ajd_standard: 0.75, igic_rate: null },
  // nominal 6% / 0.5% with mandatory 50% rebate (art.57 bis RDLeg 1/1993)
  { id: 'melilla', itp_standard: 3.0, ajd_standard: 0.25, igic_rate: null, ipsi_rate: 4.0 },
  { id: 'murcia', itp_standard: 7.75, ajd_standard: 1.5, igic_rate: null },
  { id: 'navarra', itp_standard: 6.0, ajd_standard: 0.5, igic_rate: null },
  // 4% residential — calculator prices housing (Alava NF 11/2003 art.43,
  // Bizkaia NF 1/2011 art.13, Gipuzkoa NF 18/1987 art.11)
  { id: 'pais_vasco', itp_standard: 4.0, ajd_standard: 0.0, igic_rate: null },
  { id: 'la_rioja', itp_standard: 7.0, ajd_standard: 1.0, igic_rate: null },
]

/** Indirect tax on a new build: IGIC in Canarias, IPSI in Ceuta and Melilla, IVA elsewhere. */
export function newBuildTax(region) {
  if (region?.igic_rate != null) return { name: 'IGIC', rate: region.igic_rate }
  if (region?.ipsi_rate != null) return { name: 'IPSI', rate: region.ipsi_rate }
  return { name: 'IVA', rate: IVA_RATE }
}

/**
 * Calculate ITP (property transfer tax) for a resale property.
 * Uses marginal progressive brackets if the region defines them,
 * otherwise falls back to itp_standard flat rate.
 */
export function calculateItpAmount(price, region) {
  if (region == null || !price || price <= 0) return 0

  const brackets = region.itp_brackets
  if (!brackets || brackets.length === 0) return price * (region.itp_standard || 0) / 100

  // Marginal calculation: each price tranche taxed at its bracket rate
  let total = 0
  let prev = 0
  for (const bracket of brackets) {
    const limit = bracket.upTo ?? Infinity
    const portion = Math.min(price - prev, limit - prev)
    if (portion <= 0) break
    total += portion * bracket.rate / 100
    prev = limit
    if (prev >= price) break
  }
  return Math.round(total * 100) / 100
}

export function estimateNotaryFee(price) {
  if (price == null || price < 0) return 0
  if (price < 100000) return 700
  if (price < 200000) return 850
  if (price < 400000) return 1050
  if (price < 700000) return 1150
  return 1200
}

export function estimateRegistryFee(price) {
  if (price == null || price < 0) return 0
  if (price < 100000) return 450
  if (price < 200000) return 550
  if (price < 400000) return 700
  if (price < 700000) return 850
  return 1000
}

export function calculateBuyingCost({ price, isNewBuild, regionId }) {
  const region = REGIONS.find(r => r.id === regionId)
  if (!region || !price || price < MIN_PRICE) return null

  let taxType, primaryTaxKey = 'itp', primaryTaxRate, primaryTaxAmount, ajdRate = null, ajdAmount = null

  if (isNewBuild) {
    const tax = newBuildTax(region)
    primaryTaxRate = tax.rate
    taxType = `${tax.name}+AJD`
    primaryTaxKey = tax.name.toLowerCase()
    primaryTaxAmount = price * primaryTaxRate / 100
    ajdRate = region.ajd_standard
    ajdAmount = price * ajdRate / 100
  } else {
    taxType = 'ITP'
    primaryTaxAmount = calculateItpAmount(price, region)
    primaryTaxRate = (primaryTaxAmount / price) * 100
  }

  const totalTax = primaryTaxAmount + (ajdAmount || 0)
  const notaryFee = estimateNotaryFee(price)
  const registryFee = estimateRegistryFee(price)
  const totalCosts = totalTax + notaryFee + registryFee
  const totalPct = (totalCosts / price) * 100

  const breakdown = [{ key: primaryTaxKey, rate: primaryTaxRate, amount: primaryTaxAmount }]
  if (ajdAmount > 0) breakdown.push({ key: 'ajd', rate: ajdRate, amount: ajdAmount })
  breakdown.push({ key: 'notary', rate: null, amount: notaryFee })
  breakdown.push({ key: 'registry', rate: null, amount: registryFee })

  return { taxType, primaryTaxRate, primaryTaxAmount, ajdRate, ajdAmount, totalTax, notaryFee, registryFee, totalCosts, totalPct, breakdown }
}
