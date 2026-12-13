# Which commit broke dark mode?

The toggle says **Dark**, but the page background stays light. Dark mode worked at `last-good`. There are **40 demo commits** between that tag and the broken build. Can you find the first bad one without checking them all?

This is a fictional app with real Git history. You need **Git** and a **browser**. Python 3 is optional. No packages, server, or API keys.

## Quick start

```sh
git clone https://github.com/Irshadmallisseri/dark-mode-bisect-lab.git
cd dark-mode-bisect-lab
```

Clone the repository rather than using **Download ZIP**: the challenge needs the commit history and the `last-good` tag. If you already have a clone and the tag is missing, run `git fetch --tags origin`.

Open `index.html` from your clone in a browser and click **Toggle theme**. The label changes and the card turns dark, but the background outside the card stays light. That's the bug you'll track.

## Play in five minutes

1. Start with a clean working tree (`git status --short` should print nothing). Mark the two endpoints:

   ```sh
   git bisect start
   git bisect bad ccf5b9200252
   git bisect good last-good
   ```

   The bad endpoint is demo build 40, not `HEAD`, so later README edits don't change the exercise.

2. At each candidate, reload `index.html` and toggle to **Dark**. A dark **page background** means `git bisect good`; a light one means `git bisect bad`. If you can't test a candidate, use `git bisect skip` instead of guessing.
3. Once Git reports the first bad commit, run `git show SHA` (replace `SHA` with the reported hash). What changed in the stylesheet?
4. Run `git bisect reset` to return to your original branch.

<details>
<summary>Hint: why start in the middle?</summary>

If the candidate works, the regression is later. If it fails, the first bad commit is that candidate or an earlier one. In this demo the regression appears once and stays broken.

</details>

<details>
<summary>Bonus: let Git run the check</summary>

After resetting any manual bisect, run:

```sh
git bisect start ccf5b9200252 last-good
git bisect run python3 check_theme.py
git bisect reset
```

On Windows, use `git bisect run py -3 check_theme.py` if you use the Python launcher. The checker reports 0 for a pass, 1 for the known regression, and 125 when it cannot classify a build. It inspects the stylesheet, not browser rendering.

</details>
