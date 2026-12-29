// /confirm: show the address the visitor just typed (a typo is easy to spot)
// and a button to their webmail. With no recent address the page keeps its
// generic text.
import { subscribedEmail } from './subscription-store.js'
import { webmailFor } from './webmail.js'

let email = ''
try { email = subscribedEmail(window.localStorage) } catch { /* storage blocked */ }

if (email) {
  document.querySelector('[data-confirm-email]').textContent = email
  document.querySelector('[data-confirm-to]').hidden = false

  const webmail = webmailFor(email)
  if (webmail) {
    const link = document.querySelector('[data-open-mail]')
    link.href = webmail.url
    link.querySelector('[data-mail-name]').textContent = webmail.name
    link.hidden = false
  }
}
