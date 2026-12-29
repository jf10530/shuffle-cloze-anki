# ShuffleCloze — Random Subset Cloze for Anki

This Anki add-on takes multiple clozes and shuffles them between reviews, encouraging you to rely on knowing the information rather than memorizing the individual card. Turn any list or sentence into a single card that randomly blanks out a chosen number of items each time you review it—instead of creating dozens of separate cloze cards, you can create one card that shuffles through several cloze deletions.

## Installation
Install from **AnkiWeb** using add-on code `YOUR_ADDON_CODE`, or download `shuffle_cloze.ankiaddon` from the **Releases** page and open it in Anki.

## How to Use
1. Click **Add** and choose the auto-created **ShuffleCloze** note type (fields: `Front`, `Back`, `Count`).
2. Highlight each item or phrase in the `Front` field and click **+Shuffle** (or press **`Ctrl+Shift+L`**) to wrap it in `[[L:item]]`.
3. Enter how many random items to hide in the **`Count`** field (defaults to `1` if left blank).
4. Optional: Add extra notes or context in the `Back` field.

During review, ShuffleCloze randomly hides that many items as `[...]` on the front and highlights those exact same items in green on the back. Because randomization runs in standard JavaScript inside the card template, cards continue to work on Anki Desktop, AnkiDroid, and AnkiMobile.

## Configuration
Go to **Tools → Add-ons → ShuffleCloze → Config** to customize:
- **`button_label`**: Text shown on the editor toolbar button (default: `+Shuffle`).
- **`shortcut`**: Keyboard shortcut to wrap selected text (default: `Ctrl+Shift+L`). Change this if it conflicts with another add-on.
- **`note_type_name`**: Name of the auto-created note type (default: `ShuffleCloze`).
- **`default_count`**: Default number of items to hide if the `Count` field is left blank (default: `1`).

Restart Anki after saving configuration changes.

## License
Released under the [MIT License](LICENSE).
