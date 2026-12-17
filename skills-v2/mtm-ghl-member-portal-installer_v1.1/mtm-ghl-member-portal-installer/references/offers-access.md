> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# Offers and Access

Members reach a course only through an offer. Never enroll contacts one by one.

## Read (every run)

list-offers and get-offer: for each product, list the offers that include it. Flag:
- ORPHAN: a published product in no offer.
- DRAFT OFFER: an offer in draft that holds a live product.
- CHECK: a product the owner says belongs in an offer that does not hold it.

## Add a Product to an Offer (API lane, owner yes per offer)

First ask the owner one question: "Should people already in this offer get the course too?"
- Yes: skip the API. The owner does the whole add in GHL (next section), because only the GHL screen shows the "existing members" dialog.
- No, future buyers only: continue here.

1. get-offer: read the current product list.
2. Show the owner: offer name, current products, the product to add, and this sentence: "This reaches future buyers of the offer. People already in the offer do not get it."
3. On the owner's yes: update-offer with productIds = the current list plus the new id. Never drop an existing id. Send no other field.
4. Read back with get-offer. Every earlier product and the new one must be listed.

## Add and Give to Existing Members (person lane, owner only)

The API does not accept this, and it changes what current clients can open, so the owner clicks it:
1. Client Apps > Courses > Offers > edit the offer.
2. Add Products: pick the course.
3. Dialog: "Give this product to existing offer members". Confirm. Save & Publish.
Never remove a product from an offer to make the dialog appear: removing it takes the course away from every member of that offer.

## Never

Change price, payment type, trial, coupons, visibility or the offer title. Create or delete an offer. Enroll or remove a contact.
