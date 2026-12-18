# Warm Tree: setup guide

Charms hang on a giving tree. A donor scans a charm, pledges the item, the charm lights up, and a volunteer gets an email. Do the parts in order and tick each one off.

**Files:** `index.html` is the page. `lambda_function.py` is the code that runs on AWS. This file is your guide.

## How the pieces connect
Donor's phone, then the page on **Amplify**, then **Lambda**, which saves to **DynamoDB** and sends an email through **SNS**.

## Part 1: See it work (no AWS yet)
Double-click `index.html`. Tap a charm and pledge. This is demo mode with sample data: it forgets everything on refresh. Real storage comes from Part 5.

## Part 2: GitHub
Create a **public** repository, upload these files, and commit again after every part. The judges check that the history matches the event dates.

## Part 3: AWS account
1. Sign up at aws.amazon.com and choose the **Free plan**. Signup usually asks for a payment method for verification.
2. In the console's top-right corner, pick **one Region** (for example Asia Pacific, Mumbai) and use it for every step below.
3. Open **Billing, then Budgets**, and create a zero-spend budget alert.
4. Never put AWS passwords or keys in GitHub.

## Part 4: Database and email
1. **DynamoDB, Create table.** Name `WarmTreeCharms`, partition key `id` (String), then Create.
2. **SNS, Create topic.** Type Standard, name `warm-tree-pledges`. Copy the topic **ARN**.
3. In the topic, **Create subscription.** Protocol Email, endpoint is the volunteer's email. Open the confirmation email and click **Confirm subscription**.

## Part 5: Lambda
1. **Lambda, Create function.** Author from scratch, name `warm-tree-api`, runtime Python (latest 3.x).
2. Paste all of `lambda_function.py` into the code editor, then click **Deploy**.
3. **Configuration, Environment variables.** Add `TABLE_NAME` = `WarmTreeCharms`, `TOPIC_ARN` = the ARN you copied, and `VOLUNTEER_PIN` = a PIN you choose.
4. **Configuration, Permissions.** Click the role name, then **Add permissions, Attach policies.** Add `AmazonDynamoDBFullAccess` and `AmazonSNSFullAccess`. This is broader than a real product should use. Say so in your writeup.
5. **Configuration, Function URL, Create.** Auth type **NONE**. Leave the CORS box unticked (the code handles it). Copy the URL.

## Part 6: Connect the page
Open `index.html`, paste the Function URL between the quotes in `const API_URL = "";`, save, and commit. Open the file again: it now shows real data from DynamoDB.

## Part 7: Put it online with Amplify
1. Zip `index.html` so the file sits at the top level of the zip.
2. **AWS Amplify, Create new app, Deploy without Git.** Name it, branch `main`, drag the zip in, then Save and deploy.
3. Open the link Amplify gives you. That is your live app.

## Part 8: Test like a judge
- Pledge a charm: it should light up and the volunteer email should arrive.
- Open the same charm on two phones: the second pledge must say "Someone already pledged".
- Volunteer tools with the PIN: collected, then delivered.
- Have a friend try it with no help.

## Part 9: Demo video (under 3 minutes) and submission
1. Problem and idea (30 sec). 2. Live demo: pledge, light, email arrives, volunteer steps (90 sec). 3. Show the AWS console: Amplify app, Lambda function, DynamoDB table with your charm, SNS topic (45 sec). 4. Upload to YouTube as public or unlisted and test the link in a signed-out window.

**Writeup:** problem, how it works, where AWS fits (Amplify, Lambda, DynamoDB, SNS), AI tools used (list Claude), and honest limits: sample data only, no real recipient details stored, broad permissions, QR images made by an outside service.

**Submit** on the Winter Hacks form with the repository link, video link and writeup before the Sunday midnight deadline. Aim for 6 PM.

## Your real-world plan
The donor survey cannot happen inside four days, so describe it as your next step. In real use, the app stores only a charm code, need and age group. The volunteer keeps receivers' names and contacts on a private paper list, and the printed label carries those details.

## Troubleshooting
- Page says "Could not load charms": check the Function URL, and that the Lambda has the two policies.
- Wrong PIN message: the `VOLUNTEER_PIN` variable and what you typed must match exactly.
- No email: confirm the SNS subscription, and check spam.
- Stuck? Send me a screenshot of the error.
