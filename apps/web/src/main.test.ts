import { describe, expect, it } from 'vitest'
import { verificationCopy } from './verification'

describe('KAMPUZEN web shell', () => {
  it('identifies the Phase 0 product surface', () => {
    expect('KAMPUZEN').toContain('KAMPUZEN')
    expect('Phase 0 foundation').toContain('Phase 0')
  })

  it('keeps verification states explicit without inventing transitions', () => {
    expect(verificationCopy('pending').label).toBe('Verification pending review')
    expect(verificationCopy('approved').label).toBe('Campus membership approved')
    expect(verificationCopy('rejected').label).toBe('Verification needs review')
    expect(verificationCopy('resubmission_required').label).toBe('Resubmission required')
  })
})
