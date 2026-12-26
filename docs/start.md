# From installation to first report

1. Open Marketplace from Welcome or choose Content > Marketplace in a project. Install themes from Welcome to share them across all projects. Inside an open project, theme installs go only to that project. Save the project to keep them. Manage shared theme updates and removal from Welcome. Check the Marketplaces tab for the repository listed in the [README](../README.md).
2. Browse for Beacon Fleet, Draw Odds and a theme such as Tidal Glass. Install each separately. Read the plugin permission prompt before accepting. Project read access exposes project data to the plugin. File save lets you choose an export destination.
3. Check that Tidal Glass appears under Global Settings > Themes. Welcome keeps its built-in appearance.
4. Choose New Project and select Beacon Fleet. Give your copy a new name. Select Tidal Glass in project branding and save. Open the Frigate deck and confirm it contains 12 cards.
5. With the project open, go to Marketplace > Installed > Draw Odds > Run. Filter for Lance and save a CSV. Clear the filter to export all rows.
6. Increase Lance from one to two copies, save the deck and refresh the plugin. The three-card chance rises from 25% to 42.31% because the deck now contains 13 cards.

## Login and startup

Version 1.1.0 of each theme includes a protected login layout, startup splash and embedded artwork for both screens. Reapply the updated theme to projects that still use a saved older copy. Reopen the project to see its splash.

For a protected project, enable **Use the selected Studio theme login layout, artwork and fonts** in login branding and save the published login presentation. Studio controls the sign-in fields and the project controls the public login accent and logo. Changing the theme does not enable authentication.

## Troubleshooting

- Missing listing? Browse reads the published repository. Local branches are invisible until published on the repository's default branch. Check the repository spelling and refresh.
- Size or checksum error? Cancel installation. Refresh and retry. If the mismatch persists, report the item ID and version to the maintainer.
- Empty report? Clear the search box, check the open project and save your changes. Deck tools need saved deck entries. Card Audit and Deck Overlap can legitimately return zero rows.
- Use Installed to update or remove an item. Existing projects retain their own copies of template and theme data.
