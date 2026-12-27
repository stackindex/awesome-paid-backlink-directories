# Contributing to Awesome Paid Backlink Directories

Include a paid option with a published price and a clear route to a product link. State whether the price buys review, publication, placement or an upgrade. Explain what the free route includes. Exclude link packages, resellers and ranking guarantees.

## Check the evidence

1. Open the official submission page. Check the current fee, sign-in step, review process and any badge requirement. Stop before paying or publishing.
2. Inspect a listing while signed out. Check where the main link leads and whether it uses a redirect or a `nofollow`, `sponsored` or `ugc` attribute. A sample may come from a different plan.
3. Link to the public example in parentheses after the description. If you can only confirm the destination through published terms, label the link as terms or a guide. Skip sites without public evidence of an outbound link.
4. Use clean HTTPS links without tracking or referral codes. Avoid guarantees about indexing, traffic, rankings and domain authority.

## Submit an update

[Open an issue](https://github.com/stackindex/awesome-paid-backlink-directories/issues/new) or edit [README.md](README.md). Include the official source, a public example or policy, the date you checked it and any connection you have to the directory. Keep email addresses, dashboard links, private submission receipts and unpublished product data out of public issues.

For a new entry, search for the name and domain first. Add one bullet in alphabetical order within the closest section.

```markdown
- [TopAI.tools](https://topai.tools/submit) - $47 · Fast Track covers editorial review and a listing if accepted. The site offers refunds for rejections. ([Website · nofollow](https://topai.tools/t/oxil-dev))
```

Run `python3 -I .github/scripts/check_directory.py` from the repository root to check list formatting, alphabetical order, duplicate entries and section links. A maintainer reviews the evidence separately.
