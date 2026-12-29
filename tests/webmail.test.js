import { describe, it } from 'node:test'
import assert from 'node:assert/strict'
import { webmailFor } from '../static/js/webmail.js'

describe('webmailFor', () => {
  it('opens a Gmail search in the account that was typed', () => {
    const { name, url } = webmailFor(' Ana+news@Gmail.com ')
    assert.equal(name, 'Gmail')
    const parsed = new URL(url)
    assert.equal(parsed.host, 'mail.google.com')
    assert.equal(parsed.searchParams.get('authuser'), 'Ana+news@Gmail.com')
    assert.equal(decodeURIComponent(parsed.hash), '#search/spanified in:anywhere newer_than:1d')
  })

  it('knows other common providers, including country domains', () => {
    const cases = {
      'a@hotmail.es': 'Outlook', 'a@outlook.com': 'Outlook', 'a@live.co.uk': 'Outlook',
      'a@yahoo.fr': 'Yahoo Mail', 'a@icloud.com': 'iCloud Mail', 'a@proton.me': 'Proton Mail',
      'a@gmx.de': 'GMX', 'a@web.de': 'WEB.DE', 'a@orange.fr': 'Orange',
      'a@yandex.ru': 'Yandex Mail', 'a@mail.ru': 'Mail.ru',
    }
    for (const [email, name] of Object.entries(cases)) assert.equal(webmailFor(email)?.name, name, email)
  })

  it('gives no button for typos, lookalikes, company domains and empty input', () => {
    for (const email of ['a@gmial.com', 'a@gmail.com.evil.io', 'a@notgmail.com', 'a@spanified.com', 'gmail', '', null]) {
      assert.equal(webmailFor(email), null, String(email))
    }
  })
})
