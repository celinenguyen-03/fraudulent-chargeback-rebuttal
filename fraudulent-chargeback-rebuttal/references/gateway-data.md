# Gateway data
Shopify: order timeline, expand the "captured" line, then "Information from the gateway".

| Field | Meaning | Caution |
|---|---|---|
| checks.address_line1_check / address_postal_code_check | AVS against issuer records | Claim only "pass" values |
| checks.cvc_check | CVC result | nil means unknown |
| outcome.network_status | approved_by_network = authorized | Approval is not proof of cardholder identity |
| outcome.risk_level | Gateway score | May differ from the platform's order risk; mention both |
| three_d_secure | 3DS result | nil means do not claim it |
| wallet | Apple Pay, Google Pay | nil means none recorded |
