// SynGrad product-level settings (same for every university — NOT tenant data).
// Public values only. Never put secrets here.
export const PRODUCT = {
  ownerName: import.meta.env.VITE_OWNER_NAME || "Hakutora",
  // No default: the contact line is hidden when unset.
  contactEmail: import.meta.env.VITE_CONTACT_EMAIL,
  // UAT feedback form. Set to "" to hide the Feedback card.
  feedbackFormUrl:
    "https://docs.google.com/forms/d/e/1FAIpQLSdGfwyAKbrXGJFTfthFqkmJurz4zmE1kJvYZrXFs14wBOezBw/viewform",
} as const;
