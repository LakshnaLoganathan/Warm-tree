Warm Tree: a giving tree for winter
Built for Winter Hacks (17-20 December 2026) by a team of four first-year students. Live app:
https://warm-tree.amplify.app

The problem
In winter, many people need blankets and warm clothes. Donors don't know what is needed,
volunteers can't tell which items are already promised, and two volunteers can drive to the same
pickup. Every one of those gaps costs time.

The idea
A giving tree. Each charm on the tree is one real winter need. A donor picks a charm on their phone
and pledges an item, and the charm lights up on every screen showing the tree. A volunteer is
emailed, claims the pickup, collects the item and prints a label with the receiver's name and address.
On Christmas the item is handed over and the volunteer scans the label to mark it delivered.

How it works, step by step
1. A donor opens a charm (by tapping it, or by scanning the QR on the physical charm).
2. They enter a name, what they will bring, and a phone number.
3. The charm lights up, with a thank-you message.
4. Every volunteer gets an email with the item, the donor's name and phone, and the charm
number.
5. One volunteer enters the PIN and claims the pickup. Everyone else is told it is taken.
6. The volunteer calls the donor and collects the item.
7. They print the receiver label and stick it on the item.
8. On Christmas they hand it over, scan the label's QR and tap "Handed over".

Privacy and security
1.Every receiver in this build is fictional. Real names and addresses need the receiver's consent.
2.Receiver details and donor phones are never in the public list.
3.One shared PIN is a weak lock.
4.The Function URL is public, so the PIN is what protects volunteer actions.
5.The role used here is broader than a real product should use.
6.QR images come from an outside service.
7.Never commit the PIN to GitHub.

Limits and next steps
Glowing charms on the real tree: an LED and a small Wi-Fi controller in each charm, driven
through AWS IoT Core. Not built yet.
A donor survey in one city to plan real charms.
Individual volunteer logins instead of one PIN.
Alerts per neighbourhood, so only local volunteers are emailed.
A narrower role for Lambda.
SMS and WhatsApp alerts.

### Development and Implementation

### Development and Implementation

Warm Tree was developed incrementally, starting with the core digital giving tree, donation pledging and volunteer workflow. The application was integrated with AWS services to manage donation records and notify volunteers.

During development, we improved the system by introducing duplicate-pledge prevention, volunteer pickup claiming and secure handling of receiver details. We also implemented printable receiver labels with QR codes, donor phone-number collection, visual charm indicators and automatic live updates across connected devices.

Each improvement was tested and refined to make donation coordination more reliable and user-friendly. The final implementation combines AWS Amplify, AWS Lambda, Amazon DynamoDB and Amazon SNS to provide a complete digital platform for coordinating winter donations.
