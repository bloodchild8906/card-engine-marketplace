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

## Review changes before release

Open **Change Log** before editing and keep its window open. Change a card, save the project and press Refresh. Each changed value has a separate row. Renaming a card preserves its ID, while replacing its ID produces a removal and an addition. Export the CSV before resetting. Reset uses the last displayed project snapshot, so refresh first. Closing the window loses the baseline. The tool compares card values, type assignments and ability data only. It does not track decks, layout edits or intermediate saves.

Run **Name Collisions** to catch names such as "Blue Moon" and "blue  moon". The report folds case, normalizes Unicode and collapses whitespace. Check the IDs before deciding whether two printings are intentional.

Use **Stat Efficiency** to compare cards within the same type and stat. A card with six Hull at cost four scores 1.500 Hull per cost. Zero or negative costs are excluded. Lower values may be desirable for penalties. Abilities and synergies still need playtesting.

## Test a deck before export

1. Open **Copy Limits**. Set the maximum from 1 to 30. Entries with the same ID are summed within each deck. A five-copy card at a limit of four appears with one excess copy. Use Card Audit first to spot invalid counts.
2. Open **Hand Tester**. Choose a hand size from 1 to 30. The tool randomly draws from each deck without replacement. Changing size or refreshing deals a new hand. Save an interesting deal to CSV before refreshing.
3. Use **Type Odds** with the same hand size. Check the Zero column for your essential type. In a four-card deck split evenly between two types, drawing two gives a 16.67% chance of missing either specified type. One and Two or more complete the distribution for that type.

Both hand tools cap the draw at the deck size. They use valid positive integer counts and ignore mulligans. To see mixed results in a starter, put cards of both types in one deck. The initial starter decks each contain a single type.
