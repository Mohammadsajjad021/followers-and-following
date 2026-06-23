# Instagram Followers and Following Checker

Small Python script for comparing your Instagram followers and following lists.

It reads:

- `followers_1.json`
- `following.json`

Then it prints:

- People you follow who do not follow you back
- People who follow you but you do not follow back

## How to Use

1. Put `followers_1.json` and `following.json` in this project folder.
2. Run the script:

```bash
python3 "import json.py"
```

## Download the Instagram JSON Files

1. Open Instagram and go to **Settings and activity**.
2. Open **Accounts Center**.
3. Go to **Your information and permissions**.
4. Choose **Download your information**.
5. Select **Download or transfer information**.
6. Choose your Instagram account.
7. Select **Some of your information**.
8. Choose **Followers and following**.
9. Set the format to **JSON**.
10. Create the download request and wait for Instagram to prepare the file.
11. Download and unzip the file.
12. Copy these files into this project folder:

```text
connections/followers_and_following/followers_1.json
connections/followers_and_following/following.json
```

Instagram may slightly change the menu names, but the important settings are **Download your information**, **Followers and following**, and **JSON** format.

## Privacy

The Instagram export files contain personal account data. They are ignored by Git in this project so they do not get committed accidentally.
