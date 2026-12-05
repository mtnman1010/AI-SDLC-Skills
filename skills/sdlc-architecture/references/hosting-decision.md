# Hosting decision guide

The SME chooses where the product runs (decision D4). The AI prepares this brief so the choice is quick and informed. Prices change often: always check the provider's pricing page on the day and record the date.

## 1. Hosting needs

Fill this from approved requirements and budget before comparing providers.

| Need | Value | Source |
| --- | --- | --- |
| Product type | e.g. marketing site, web app, mobile backend, API, internal tool | |
| Expected users and traffic in year one | e.g. 200 users, 5,000 requests a day | |
| Data stored | e.g. accounts, payments, health data, files | |
| Data sensitivity and residency | e.g. personal data, must stay in the EU | |
| Uptime need | e.g. business hours only, 99.9% | |
| Monthly hosting budget | | DEC-### |
| Who operates it | SME alone, a contractor, an IT team | |
| Existing accounts or skills | e.g. SME already pays for Hostinger; company uses Microsoft 365 | |
| Required services | database, auth, file storage, email, background jobs, AI APIs | |

## 2. Candidate types

| Type | Examples | Usually fits | Watch out for |
| --- | --- | --- | --- |
| Shared or VPS web hosting | Hostinger, other shared hosts | Simple sites, PHP or Node apps, low cost, SME already has an account | You run updates, backups and security on a VPS; limited scaling |
| Frontend platform plus backend-as-a-service | Vercel or Netlify with Supabase or Firebase | Modern web apps, small teams, fast start, built-in auth and database | Usage-based bills, vendor lock-in, free-tier limits and pauses |
| Major cloud | Azure, AWS, Google Cloud | Enterprise needs, compliance, Microsoft or Amazon ecosystems, complex scaling | Setup and operating effort, many billing items, easy to overspend |
| App platforms | Render, Fly.io, Railway, Azure App Service, AWS Amplify | Containerized or full-stack apps without managing servers | Per-service pricing, region choice, cold starts on cheap tiers |

These are starting points, not endorsements. Confirm every capability in the provider's current documentation.

## 3. Comparison table (present this to the SME)

| Criterion | Option A | Option B | Option C |
| --- | --- | --- | --- |
| Estimated monthly cost at expected usage (date checked) | | | |
| Cost at 10× usage | | | |
| Setup effort (hours, who) | | | |
| Ongoing operating effort | | | |
| Fits required services | | | |
| Data region and compliance | | | |
| Backups and recovery | | | |
| Security features (auth, encryption, access control) | | | |
| Lock-in and exit path | | | |
| Fits the SME's existing accounts and skills | | | |

Add one plain-language paragraph: the recommendation, why, and what the SME gives up by choosing it.

## 4. After the decision

- Record DEC-### with the SME's answer, date and the checked prices.
- Note any new recurring cost as a D5 decision if it was not part of the hosting decision.
- Creating accounts, entering payment details and deploying all need explicit SME authorization (D9). Never ask for credentials in chat.
- Revisit when traffic, budget, data sensitivity or provider terms change materially.
