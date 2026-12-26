# Project tools

Each report runs on demand. Refresh after editing a project. The filter searches all columns, ignoring case. Save filtered CSV includes only matching rows. Keep exports private if your game contains unpublished material.

## Before a print run

1. Run **Card Audit**. Repair unknown card IDs, invalid copy counts, missing card types, blank required bindings and nonnumeric Number values. Zero is a valid field value. This check does not evaluate game rules or rendered text fit.
2. Open **Print List**. Copies are summed across every deck, assuming all decks need physical copies at once. Search for Unused to find candidates for review. Check shared cards before ordering if players reuse a single collection.
3. Run **Deck Overlap**. Each shared entry lists the other decks using that ID. Two cards with identical names and different IDs remain distinct.

## Tune a deck

**Cost Curve** groups copies by the numeric cost binding. A card with four copies in a 20-card deck contributes 20%. Unknown includes missing costs and unresolved IDs. Review these before comparing curves. Count-based tools ignore nonpositive or noninteger counts.

**Draw Odds** groups repeated entries by ID. For a hand of h from N cards with k copies, the chance of at least one is one minus the probability of missing on every draw. The first miss has probability (N-k)/N. Each subsequent miss removes one non-target card from the calculation. N/A means the hand exceeds the deck. Mulligans, tutors and special setup rules are excluded.

## Prepare localization

**Translation Sheet** exports nonempty, nonnumeric string values, including category labels and possible internal identifiers. Filter by field, review the source text and give the CSV to your translator. Length counts JavaScript UTF-16 units. Enter translations in Studio using the ID and field columns. The plugin does not import translations. Spreadsheet-sensitive cells may begin with a protective apostrophe.
