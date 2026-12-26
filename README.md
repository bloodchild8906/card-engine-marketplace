# Card Engine Marketplace

Themes, project templates and plugins for Card Engine Studio.

## Use it

In Studio, open the **Marketplace**, choose an item and select **Install**. If this marketplace is not listed, add `bloodchild8906/card-engine-marketplace` on the **Marketplaces** tab.

## What is here

| Folder | Contents |
| --- | --- |
| `themes` | Studio colors, fonts and layout (`.cengine-theme`) |
| `templates` | Starting points for a new project (`.cengine-project`) |
| `plugins` | Tools that run in their own window (`.cengine-plugin`) |
| `previews` | Pictures shown in the marketplace |
| `cengine-marketplace.json` | The listing Studio reads, with a checksum for every file |

Studio installs a file only when it matches the checksum in the listing. Plugins have no internet access and ask for permission before they are installed.

## Choose a starting point

- [Install and run your first report](docs/start.md)
- [Compare eight theme palettes](docs/themes.md)
- [Try five tabletop playtests with deck lists](docs/playtests.md)
- [Use the six project tools](docs/tools.md)
- [Build, test and contribute packages](docs/authoring.md)

For a first session, create **Beacon Fleet** and run **Draw Odds**. A single Lance in the 12-card Frigate deck has a 25% chance of appearing in a three-card hand. Change its count and refresh the report to see the difference.
