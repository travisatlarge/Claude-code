> © 2026 Launchr, Inc. Part of mtm-ghl-member-portal-installer, an internal agent skill of Travis Houston. See LICENSE.md at the skill root.

# Offers and Access

Members reach a course only through an offer. The skill reads offers and drafts the click path. It never changes an offer.

## Why Owner Only

Adding a product to an offer changes what paying members receive. "Give this product to existing offer members" unlocks it at once for everyone already in the offer. Both are account changes for people, so they stay with the owner under the never-list (line 5).

## Read

list-offers and get-offer: for each product, list the offers that include it. Flag:
- ORPHAN: a published product in no offer.
- DRAFT OFFER: an offer in draft that holds a live product.
- CHECK: a product the owner says belongs in an offer that does not hold it.

## Draft Click Path for the Owner

1. Client Apps > Courses > Offers.
2. Edit (pencil) on the offer.
3. Add Products: type the course name, select it.
4. Dialog "Add [product] to offer": "Don't give this product to any existing offer members" is the default and reaches future buyers only. "Give this product to existing offer members" reaches everyone in the offer now. The owner picks.
5. Confirm. Save & Publish.
6. Repeat per offer.

## Offer Map (read 2026-12-17, refresh on every run)

The membership offers at the time of the walkthrough: "Map To Millions Mastery" (recurring) and "MTM - Accelerator Mastermind". Each product also has its own single-product offer. Product counts and membership change; always read them fresh.
