# Logos and menu pictures

Seen in the untouched game.

## Team logos
One team's logo is in the game many times. For Los Angeles (`t13`) there are 14 under `teamlogos`, for Dallas 23:

| Folder | Size | Look |
|---|---|---|
| `extrasmall`, `small`, `medium`, `large` | 80, 128, 256, 512 square | Full colour |
| `smallglossy`, `mediumglossy` | 128, 256 square | With a shine; full colour, or grey (Dallas) |
| `extrasmallmono`, `largemono`, `extralargemono` | 80, 512, 1024 square | One colour |
| `hutcardsmalllogo`, `hutcardplayoffs`, `hutcardmedium` | 80, 92, 256 square | Cards |
| `hutcardbw`, `hutcardfreeagency` | 332x464, 332x152 | Cards; the first is large, one colour, and runs off the edge |
| `smallstylized`, `mediumstylized`, `largestylized`, each `left` and `right` | | Tilted, with depth. Not every team has them |
| `hutcardrare`: bronze, silver, gold | | One metal colour. Not every team has them |

`hutcardfreeagency` is a solid tile with the team's name, `hutcardplayoffs` a Stanley Cup badge with a small logo. The others have a see-through background. For the menus and the score, the first four rows' `extrasmall` to `large` and the glossy two come first.

## Crests of the create zone
`content/common/logo/<team>/logo_<team>_color`, 1024x1024, may be all black. Its shape is in `_recolor1` to `_recolor3` (red, green and blue mark places)
and in `_alpha`. A helper cannot make a full-colour crest there. The crest on the ice is the jersey's own: see `jersey.md`.

## Jersey pictures in the menus
`teamjerseys.../jersey...`, 320x380, 512x512 and 168x168: a finished 3D picture of the jersey, turned a little, on a see-through background. The
numbers in the name do not say the team by themselves; the name in `list_slots` does.

## Menus
Backgrounds are mostly 1920x1080, and tiles 424x652. Text and buttons are drawn on top of them.
A name with `9slice` is stretched by the game from its corners: leave it.
