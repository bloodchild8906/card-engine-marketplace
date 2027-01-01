# Card Engine Marketplace

Themes, project templates and plugins for Card Engine Studio.

## Browse the marketplace

[View all 55 package pages, artwork and descriptions](CATALOGUE.md). Studio reads the same listing, cover image and native detail manifest for each package.

## Submit and review

[Upload a package](docs/upload.md) / [Contribution checklist](CONTRIBUTING.md) / [Review and release process](docs/review.md)

Submit themes, project templates and plugins through a pull request. Include editable source, redistribution terms and Studio test evidence.

## Use it

In Studio, open the **Marketplace**, choose an item and select **Install**. If this marketplace is not listed, add `bloodchild8906/card-engine-marketplace` on the **Marketplaces** tab.

## What is here

| Folder | Contents |
| --- | --- |
| `themes` | Studio colors, fonts and layout (`.cengine-theme`) |
| `templates` | Starting points for a new project (`.cengine-project`) |
| `plugins` | Tools that run in their own window (`.cengine-plugin`) |
| `previews` | Individual package covers and genuine theme screenshots |
| `icons` | Individual raster package icons |
| `details` | Native Studio detail JSON and GitHub product pages |
| `cengine-marketplace.json` | The listing Studio reads, with a checksum for every file |

Studio installs a file only when it matches the checksum in the listing. Plugins have no internet access and ask for permission before they are installed.

## Everything listed

[All 55 downloads](docs/downloads.md): 16 themes, 18 project types and 21 plugins. Each one is a separate file and installs on its own. The theme and the eight project types that come with Studio are listed too.

## Choose a starting point

- [Install and run your first report](docs/start.md)
- [Compare all 16 themes across login, splash, homepage and palette previews](docs/themes.md)
- [Try nine tabletop playtests with deck lists](docs/playtests.md)
- [Use the twenty project tools](docs/tools.md)
- [Build, test and contribute packages](docs/authoring.md)

For a first session, create **Beacon Fleet** and run **Draw Odds**. A single Lance in the 12-card Frigate deck has a 25% chance of appearing in a three-card hand. Change its count and refresh the report to see the difference.

## More ways to playtest

Try [Clockwork Cup or Sky Orchard](docs/playtests.md) for a two-player draft, [Reef Rescue](docs/playtests.md) for cooperative scoring or [Night Courier](docs/playtests.md) for route planning. Each starter includes eight original card records, two layouts and two 12-card decks.

- [Compare edits](docs/tools.md#review-changes-before-release) with Change Log, Name Collisions and Stat Efficiency.
- [Test a deck](docs/tools.md#test-a-deck-before-export) with Hand Tester, Type Odds and Copy Limits.

## Research and production tools

- [Design a playtest](docs/tools.md#design-a-playtest) with Seat Crossover, Match Sample Size and Draw Diversity.
- [Compare designs](docs/tools.md#compare-designs) with Dominance Review, Deck Distance and Keyword Miner.
- [Plan physical stock](docs/tools.md#plan-physical-stock) with Shared Collection and Sleeve Budget.

## Artwork attribution

The package artwork incorporates Lucide icon glyphs. See [third-party artwork licences](THIRD-PARTY-ARTWORK-LICENSES.txt).
