import { describe, it } from 'node:test'
import assert from 'node:assert/strict'
import {
  SUBSCRIBED_KEY,
  markSubscribed,
  isSubscribed,
  subscribedEmail,
} from '../static/js/subscription-store.js'

function memStorage() {
  const map = new Map()
  return {
    getItem: k => (map.has(k) ? map.get(k) : null),
    setItem: (k, v) => { map.set(k, v) },
  }
}

describe('subscription store (site-wide opt-in record)', () => {
  it('is false on a fresh storage', () => {
    assert.equal(isSubscribed(memStorage()), false)
  })

  it('markSubscribed flips it and keeps the email', () => {
    const s = memStorage()
    assert.equal(markSubscribed(s, 'reader@site.com'), true)
    assert.equal(isSubscribed(s), true)
    const raw = JSON.parse(s.getItem(SUBSCRIBED_KEY))
    assert.equal(raw.subscribed, true)
    assert.equal(raw.email, 'reader@site.com')
    assert.ok(raw.at)
  })

  it('survives broken JSON and broken storage (private mode)', () => {
    const s = memStorage()
    s.setItem(SUBSCRIBED_KEY, '{broken')
    assert.equal(isSubscribed(s), false)
    const bad = { getItem: () => { throw new Error('deny') }, setItem: () => { throw new Error('deny') } }
    assert.equal(isSubscribed(bad), false)
    assert.equal(markSubscribed(bad, 'a@b.com'), false)
  })
})

describe('subscribedEmail', () => {
  it('returns the stored address, or an empty string when there is none', () => {
    const storage = memStorage()
    assert.equal(subscribedEmail(storage), '')
    markSubscribed(storage, 'a@b.com')
    assert.equal(subscribedEmail(storage), 'a@b.com')
    storage.setItem(SUBSCRIBED_KEY, 'not json')
    assert.equal(subscribedEmail(storage), '')
    assert.equal(subscribedEmail(null), '')
  })

  it('forgets the address after an hour, or when the record has no date', () => {
    const storage = memStorage()
    const at = '2026-01-01T10:00:00.000Z'
    storage.setItem(SUBSCRIBED_KEY, JSON.stringify({ subscribed: true, email: 'a@b.com', at }))
    assert.equal(subscribedEmail(storage, Date.parse('2026-01-01T10:59:00Z')), 'a@b.com')
    assert.equal(subscribedEmail(storage, Date.parse('2026-01-01T11:00:00Z')), '')
    storage.setItem(SUBSCRIBED_KEY, JSON.stringify({ subscribed: true, email: 'a@b.com' }))
    assert.equal(subscribedEmail(storage), '')
    assert.equal(isSubscribed(storage), true)
  })
})
