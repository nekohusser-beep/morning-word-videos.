# Kingdom Impact Etsy: the 5 "unavailable" listings, checked with Etsy's own data (Wed Dec 23 2026, overnight run)

Nothing changed on Etsy. Nothing spent. Prompt frame: "Act as an Etsy Niche Product Researcher" (tools/prompts-chat), for the check list only.

## What I found
Yesterday's run saw 5 older listings showing "Sorry, this item is unavailable" and could not tell why from the outside. Tonight I asked Etsy's own listing data directly (read-only, our app key, run 51254720314):

| Listing | What it is | Etsy says |
|---|---|---|
| 4556174597 | Crown and Cross Hoodie | not found (not active) |
| 4557038899 | Cowboy Boots and Sunflowers | not found (not active) |
| 4555871971 | Crown and Cross Mug | not found (not active) |
| 4485247232 | John 3:16 Tee | not found (not active) |
| 4555708315 | Crown and Cross Crewneck | not found (not active) |
| 4636761518 | Track Jacket (check) | active, renewed Dec 10, runs to Apr 10 2027 |
| 4484833135 | He Is Risen tee (check) | active, renewed Dec 9, runs to Apr 9 2027 |

Etsy only shows active listings to the public, so "not found" means each of the 5 is expired, sold out, switched off or deleted. Which one is still unknown: only the signed-in shop can see that.
The best lead: the He Is Risen tee is as old as the John 3:16 tee (its listing number is right next to it), and it was renewed on Dec 9. The 5 dead ones were not renewed. Etsy listings run 4 months, so the likeliest story is that these 5 ran out and were left off when the others were renewed on Dec 9-10. That is likely, not proven.
The shop page counts 193 active listings, so these 5 are a small slice. None of our YouTube descriptions link to them (checked Dec 22), so no video sends people to a dead page.

## The fix, ready to go
1. One tap from Neko: open this Etsy sign-in link and tap Allow (made tonight, run 51255497474). The page you land on will show an error; that is expected. Send me (or Lumi) the full address from the address bar and the next run finishes the sign-in:
   https://www.etsy.com/oauth/connect?response_type=code&redirect_uri=https%3A%2F%2Fcloud.anythingmcp.com%2Fapi%2Fmcp-oauth%2Fcallback&scope=email_r%20shops_r%20listings_r%20listings_w%20listings_d%20transactions_r&client_id=e589x6rqmm1xebohpq6ms6qv&state=2zGwls7gzRqXzQny&code_challenge=eWipBt43jSUaGeBPIU_W4PjSOEAh8eBmmedoczGRaO8&code_challenge_method=S256
2. Once signed in, the read job below shows the real state of each one (expired, sold out, or off). It costs nothing: tools/etsy-push/queue job
   ```
   [{"cmd":"get","listing_id":4556174597},{"cmd":"get","listing_id":4557038899},{"cmd":"get","listing_id":4555871971},{"cmd":"get","listing_id":4485247232},{"cmd":"get","listing_id":4555708315}]
   ```
3. If they are expired, bringing each one back is a renewal, and Etsy charges its listing fee for that ($0.20 each, $1.00 for all 5). That is a spend, so it waits for Neko's yes on the exact listings. The renew job is written and NOT queued: etsy-job-renew-5.json in this folder.
   If any one is sold out instead, the fix is free: set its quantity back (Printify items should never sell out).

## Neko's part
Tap the link above and tap Allow. Then, if they turn out expired, say "renew the 5" (or name which ones) to approve the $1.00.
