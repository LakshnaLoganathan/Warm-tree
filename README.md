# Warm Tree: a giving tree for winter

Built for **Winter Hacks (17-20 December 2026)** by a team of four first-year students.
**Live app:** https://warm-tree.amplify.app

## The problem
In winter, many people need blankets and warm clothes. Donors don't know what is needed, volunteers can't tell which items are already promised, and two volunteers can drive to the same pickup. Every one of those gaps costs time.

## The idea
A giving tree. Each charm on the tree is one real winter need. A donor picks a charm on their phone and pledges an item, and the charm lights up on every screen showing the tree. A volunteer is emailed, claims the pickup, collects the item and prints a label with the receiver's name and address. On Christmas the item is handed over and the volunteer scans the label to mark it delivered.

## How it works, step by step
1. A donor opens a charm (by tapping it, or by scanning the QR on the physical charm).
2. They enter a name, what they will bring, and a phone number.
3. The charm lights up, with a thank-you message.
4. Every volunteer gets an email with the item, the donor's name and phone, and the charm number.
5. One volunteer enters the PIN and claims the pickup. Everyone else is told it is taken.
6. The volunteer calls the donor and collects the item.
7. They print the receiver label and stick it on the item.
8. On Christmas they hand it over, scan the label's QR and tap "Handed over".

## Every feature, and how it speeds things up
| Feature | What it does | How it speeds things up |
|---|---|---|
| Giving tree with numbered charms | One circle per need, with its number on it | Donors and volunteers find the right charm at a glance |
| Colour key (grey and gold) | Grey is waiting, gold is someone helping | Status is understood without reading |
| Counter ("x of y charms lit") | Shows progress above the tree | Volunteers see how much is still needed |
| Charm panel | Shows the item and who it is for (age group only) | Donors know exactly what to bring |
| Charm QR link | A link such as `/#c5` opens that exact charm | A scan replaces searching the tree |
| White ring | Outlines the charm you opened | No hunting for your charm |
| Pledge form | Name, item (pre-filled) and phone number | One short form, with the item already filled in |
| Thank-you, scroll and pulse | After pledging, the page scrolls up and the charm pulses | The donor sees the result of their action at once |
| Live refresh (5 seconds) | Every open screen updates by itself | A screen next to the real tree lights up with no reload |
| New-charm pulse | A charm lit on another device pulses on every screen | Volunteers notice new pledges |
| No double pledge | The database accepts only the first pledge for a charm | Nobody brings a duplicate item |
| Pledge email (SNS) | Emails every volunteer: item, donor name, donor phone, charm | Volunteers don't need to check the app |
| Volunteer PIN | Locks claim, label, collected and delivered | Only volunteers change statuses |
| Claim button | The first volunteer to press it locks the pickup | Two volunteers never go for the same item |
| Claim email | Tells all volunteers who is collecting | Others stop at once |
| Donor phone number | Stored privately and shown only in the volunteer email | One call arranges the pickup |
| Private receiver details | Name and address are stored per charm and never sent to the public list | Details are ready without exposing them |
| Receiver label | Prints name, address, item and charm number, with no donor details | One tap replaces writing labels by hand |
| Print dialog | Works with any printer paired to the volunteer's device, including portable ones | No special software |
| Step order | Collected only after pledged, delivered only after collected | Statuses can't be skipped by mistake |
| Label QR | Scanning the label opens its charm | Marking delivery takes a few seconds |
| Sample data on first run | The table fills itself with 8 fictional charms | No manual data entry |
| Practice mode | With `API_URL` empty, the page runs on its own with sample data | You can test without AWS |
| Safe text and limits | User text is escaped, and lengths are capped | Bad input can't break the page |
| Keyboard and screen-reader support | Charms respond to the Enter key and have labels | Usable by more people |
| Mobile layout | The page fits phone screens | Most donors use phones |

## Architecture
Browser (phone, laptop or tree screen) calls **AWS Amplify** (hosts the page), which calls **AWS Lambda** (runs the logic through a Function URL). Lambda reads and writes **Amazon DynamoDB** (stores charms) and publishes to **Amazon SNS** (emails volunteers).

| Action | Who | What it does |
|---|---|---|
| `list` | Anyone | Returns all charms without private fields |
| `pledge` | Anyone | Pledges an open charm, once only, then emails volunteers |
| `claim` | Volunteer (PIN) | Locks the pickup for one volunteer |
| `label` | Volunteer (PIN) | Returns the receiver's name and address for a pledged charm |
| `collect` | Volunteer (PIN) | Moves pledged to collected |
| `deliver` | Volunteer (PIN) | Moves collected to delivered |

## Set it up yourself
1. **AWS account:** sign up, choose the Free plan, set a zero-spend budget, and use one Region (Mumbai, `ap-south-1`) everywhere.
2. **DynamoDB:** create the table `WarmTreeCharms` with partition key `id` (String).
3. **SNS:** create the Standard topic `warm-tree-pledges`, add each volunteer's email as a subscription, and have each person click Confirm in their email.
4. **Lambda:** create `warm-tree-api` (Python), paste `lambda_function.py`, click Deploy, and set the variables `TABLE_NAME`, `TOPIC_ARN` (the topic ARN) and `VOLUNTEER_PIN`. The function's role needs DynamoDB and SNS access.
5. **Function URL:** create one with Auth type NONE and leave CORS unticked, because the code sends the CORS headers.
6. **Page:** paste the Function URL into `API_URL` in `index.html`.
7. **Amplify:** create an app by zip upload, upload a zip holding `index.html`, and for updates use Deployments, then Create deployment.
8. **First run:** open the page. The first load fills the table with sample charms.

## Test checklist
- Pledge a charm: it turns gold, stays gold after a refresh, and the email arrives.
- Open the same charm on two devices: the second pledge is refused.
- Pledge on a phone: a laptop showing the tree lights up within about 5 seconds.
- Claim with the PIN, then claim again: the second claim is refused.
- Print a label: it shows the receiver and no donor details.
- Mark collected, then delivered.

## Privacy and security
- Every receiver in this build is **fictional**. Real names and addresses need the receiver's consent.
- Receiver details and donor phones are never in the public list.
- One shared PIN is a weak lock.
- The Function URL is public, so the PIN is what protects volunteer actions.
- The role used here is broader than a real product should use.
- QR images come from an outside service.
- Never commit the PIN to GitHub.

## Limits and next steps
- **Glowing charms on the real tree:** an LED and a small Wi-Fi controller in each charm, driven through AWS IoT Core. Not built yet.
- A donor survey in one city to plan real charms.
- Individual volunteer logins instead of one PIN.
- Alerts per neighbourhood, so only local volunteers are emailed.
- A narrower role for Lambda.
- SMS and WhatsApp alerts.

## How it was built (changes in order)
1. **First version:** tree, pledge, volunteer steps, AWS setup.
2. **Fix:** `item` is a reserved word in DynamoDB, which made every pledge fail, so updates now use name placeholders.
3. **Gold only:** collected and delivered charms stay gold, and the panel text still shows the step.
4. **Claim button:** stops two volunteers collecting the same item.
5. **Receiver details and label:** details are stored privately and printed for volunteers only.
6. **Donor phone:** lets a volunteer call the donor.
7. **Ring and pulse:** a donor can see which charm is theirs.
8. **Live refresh and numbers:** a screen near the tree updates by itself.

## AI tools used
Claude (Anthropic) helped plan the project, write the code and explain AWS. Our team set up AWS, tested every step and made the decisions.
