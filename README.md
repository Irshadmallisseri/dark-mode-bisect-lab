# Which commit broke dark mode?

The toggle says **Dark**, but the page is still white. The last tagged version definitely worked. There are 40 commits between that version and the broken tip.

**Your challenge:** Find the first broken commit without checking all 40. This is a fictional app with real Git history. You need Git, a browser for the visual demo, and optionally Python 3 for a repeatable check. No packages, servers, or API keys.

## Play in five minutes

1. On the latest commit, open `index.html` as a local file and click **Toggle theme**. The label changes to **Dark**, but the background stays light. At each later checkout, reload and click the toggle again.
2. Start the search from a **clean working tree**:

   ```sh
   git bisect start
   git bisect bad HEAD
   git bisect good last-good
   ```

3. Git checks out a candidate. Reload the demo and test the toggle, or run `python3 check_theme.py` (`py -3 check_theme.py` on Windows). If it works, run `git bisect good`; if it fails, run `git bisect bad`. Repeat until Git reports the first bad commit.
4. Inspect the reported change with `git show <reported-hash>` (replace the placeholder). When done, run `git bisect reset` to return to your starting branch.

<details>
<summary>Hint: why test a middle commit?</summary>

If the middle still works, search the later half. If it is broken, search the earlier half, including the tested commit as the known bad boundary. This demo introduces the bug once and never fixes it in the range.

</details>

<details>
<summary>Bonus: automate the search</summary>

Start a fresh bisect with the same good and bad endpoints, then run `git bisect run python3 check_theme.py` (Windows: `git bisect run py -3 check_theme.py`). The checker returns 0 when good, 1 for the known regression, and 125 if it cannot classify the build. Run `git bisect reset` afterward.

</details>

The checker inspects the actual stylesheet used by the demo. It is not a substitute for a full browser rendering test.
