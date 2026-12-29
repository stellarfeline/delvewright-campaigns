# Hold one of Torvald's old blades, and lay it on the stone.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-hold ht_tell 1
schedule function {{own:tell/whet_hold_said}} 3t
