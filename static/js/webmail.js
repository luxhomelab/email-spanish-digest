// Webmail lookup by address domain (no DOM), for the "Open Gmail" button on
// /confirm. Only the domain is checked, so a company address hosted on Google
// or Microsoft gets no button.

const PROVIDERS = [
  // authuser picks the right account when several are signed in; the search
  // finds our email in any folder, spam included. Gmail does not document
  // these parameters: if it ignores them, the link still opens Gmail.
  ['Gmail', /^(gmail|googlemail)\.com$/, email =>
    `https://mail.google.com/mail/u/?authuser=${encodeURIComponent(email)}#search/${encodeURIComponent('spanified in:anywhere newer_than:1d')}`],
  ['Outlook', /^((outlook|hotmail|live)\.(com|[a-z]{2}|com?\.[a-z]{2})|msn\.com)$/, () => 'https://outlook.live.com/mail/'],
  ['Yahoo Mail', /^(yahoo\.(com|[a-z]{2}|com?\.[a-z]{2})|ymail\.com|rocketmail\.com)$/, () => 'https://mail.yahoo.com/'],
  ['iCloud Mail', /^(icloud|me|mac)\.com$/, () => 'https://www.icloud.com/mail'],
  ['Proton Mail', /^(proton\.me|protonmail\.com|pm\.me)$/, () => 'https://mail.proton.me/'],
  ['AOL Mail', /^aol\.com$/, () => 'https://mail.aol.com/'],
  ['GMX', /^gmx\.(de|net|at|ch)$/, () => 'https://www.gmx.net/'],
  ['WEB.DE', /^web\.de$/, () => 'https://web.de/'],
  ['Orange', /^(orange|wanadoo)\.fr$/, () => 'https://mail.orange.fr/'],
  ['Free', /^free\.fr$/, () => 'https://webmail.free.fr/'],
  ['Yandex Mail', /^(yandex\.(ru|com|by|kz)|ya\.ru)$/, () => 'https://mail.yandex.ru/'],
  ['Mail.ru', /^(mail|bk|inbox|list)\.ru$/, () => 'https://e.mail.ru/inbox'],
]

export function webmailFor(email) {
  const address = String(email || '').trim()
  const domain = address.slice(address.lastIndexOf('@') + 1).toLowerCase()
  const match = PROVIDERS.find(([, domains]) => domains.test(domain))
  return match ? { name: match[0], url: match[2](address) } : null
}
