export function verificationCopy(status: string) {
  if (status === 'approved') return { label: 'Campus membership approved', body: 'You can now join campus communities and connect with intent.' }
  if (status === 'rejected') return { label: 'Verification needs review', body: 'Your submission was not approved. Review the requested evidence and resubmit when ready.' }
  if (status === 'resubmission_required') return { label: 'Resubmission required', body: 'Your private verification record needs another submission. Your public identity stays unchanged.' }
  return { label: 'Verification pending review', body: 'We will keep the evidence private while a verification path is completed.' }
}
