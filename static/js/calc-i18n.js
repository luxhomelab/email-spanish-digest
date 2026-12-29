// Calculator UI language: strings and number formats for the DOM wiring files.
//
// The page language comes from <html lang> (build.py renders every language's
// calculator pages with page_lang). Strings are gettext-style: the English
// text is the key, and a per-calculator dictionary (static/js/<calc>-<lang>.js,
// loaded only on that language's pages) maps it. A missing or empty value falls
// back to English. Pure module: no DOM access unless pageLang() is called, so
// node tests can import it.

const NBSP = String.fromCharCode(0xa0) // no-break space

// Number format per language; one that is not listed uses its own code.
const LOCALES = { en: 'en-US', es: 'es-ES', ru: 'ru-RU', de: 'de-DE', fr: 'fr-FR' }
// Languages that put a (no-break) space before "%".
const PERCENT_SPACE = ['es', 'de', 'fr']

/** Language code of the document: 'es' for <html lang="es-ES">; 'en' by default. */
export function pageLang(doc = globalThis.document) {
  const lang = (doc && doc.documentElement && doc.documentElement.lang) || 'en'
  return lang.toLowerCase().split('-')[0]
}

/**
 * The page language's dictionary, or {} (English) on English pages and when
 * the language has no dictionary file yet.
 * loader: lang => import(`./<calc>-${lang}.js`)
 */
export async function loadDict(lang, loader) {
  if (lang === 'en') return {}
  try {
    return (await loader(lang)).default || {}
  } catch {
    return {}
  }
}

/**
 * t(key, vars), number and currency formatting for one language.
 * English output matches what the calculators printed before i18n (en-US
 * grouping, plain space before €). Every other language gets its own locale
 * with grouping from 1000 and a no-break space (`gap`) before €; before % only
 * the ones in PERCENT_SPACE (`pctGap`).
 *
 * A dictionary value may be an object of plural forms picked by vars.n, with
 * the category names of Intl.PluralRules: { one, few, many } in Russian,
 * { one, other } in German and French.
 */
export function createI18n(lang = 'en', dict = {}) {
  const en = lang === 'en'
  const es = lang === 'es'
  const locale = LOCALES[lang] || lang
  const gap = en ? ' ' : NBSP
  const pctGap = PERCENT_SPACE.includes(lang) ? NBSP : ''
  const formatters = new Map()
  const plurals = new Intl.PluralRules(locale)

  function t(key, vars) {
    let s = Object.prototype.hasOwnProperty.call(dict, key) ? dict[key] : ''
    if (s && typeof s === 'object') s = s[plurals.select(Number(vars && vars.n))] || s.many || s.other
    if (!s) s = key
    if (vars) s = s.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? String(vars[k]) : m))
    return s
  }

  /** Plain number with fixed decimals: 1234.5 -> "1,234.50" / "1.234,50". */
  function num(n, minDigits = 0, maxDigits = minDigits) {
    const key = `${minDigits}:${maxDigits}`
    let f = formatters.get(key)
    if (!f) {
      f = new Intl.NumberFormat(locale, {
        minimumFractionDigits: minDigits,
        maximumFractionDigits: maxDigits,
        useGrouping: en ? true : 'always',
      })
      formatters.set(key, f)
    }
    // French groups with a narrow no-break space; the pages use the normal one.
    return f.format(n).replace(/\u202f/g, NBSP)
  }

  /** Percent of a fraction: 0.077 -> "7.7%" / "7,7 %" (es) / "7,7%" (ru). */
  function pct(fraction, digits = 1) {
    if (!Number.isFinite(fraction)) return '—'
    return pctOf(fraction * 100, digits)
  }

  /** Percent of a number already in percent: 7.7 -> "7.7%" / "7,7 %" (es) / "7,7%" (ru). */
  function pctOf(value, digits = 1) {
    if (!Number.isFinite(value)) return '—'
    return en ? `${value.toFixed(digits)}%` : `${num(value, digits)}${pctGap}%`
  }

  /** Decimal with a fixed number of digits, as toFixed() but localised. */
  function fixed(n, digits) {
    return en ? Number(n).toFixed(digits) : num(n, digits)
  }

  /** A number typed by the user, shown as entered in English: 7.5 -> "7.5" / "7,5". */
  function raw(v, maxDigits = 2) {
    return en ? String(v) : num(Number(v), 0, maxDigits)
  }

  /** The same for a percentage: 7.5 -> "7.5%" / "7,5 %". */
  function rawPct(v) {
    return `${raw(v)}${pctGap}%`
  }

  return { lang, locale, en, es, gap, pctGap, raw, rawPct, t, num, pct, pctOf, fixed, NBSP }
}
