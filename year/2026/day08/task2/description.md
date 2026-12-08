# --- Part Two ---

The pass facility warden says the pass password word does not pass. The Elves look worried for a moment, but then realize they forgot to tell you about a recent change to the security protocol:

You need to add `100000000000000` to the "Password start" value.

So, using the same example as before:
```
Seed: abcde
Password start: 60
Password length: 8
```

The actual password start value you would need to use in this example is `100000000000060`. After running the string extension algorithm a bit longer, you can find the correct password in the extended string by looking at the 8 letters starting with the 100000000000060th letter: `**edebcaac**`.

Add `100000000000000` to your password start. **What is the new password?**
