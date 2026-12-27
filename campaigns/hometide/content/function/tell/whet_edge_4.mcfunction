# That's an edge. All four are done.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-edge-4 ht_tell 1
schedule function {{own:tell/whet_edge_4_said}} 3t
