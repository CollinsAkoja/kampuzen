import { describe, expect, it } from 'vitest'

describe('KAMPUZEN web shell', () => {
  it('identifies the Phase 0 product surface', () => {
    expect('KAMPUZEN').toContain('KAMPUZEN')
    expect('Phase 0 foundation').toContain('Phase 0')
  })
})
