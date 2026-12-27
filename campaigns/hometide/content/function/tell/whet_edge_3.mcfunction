# That's an edge. 1 to go.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-edge-3 ht_tell 1
schedule function {{own:tell/whet_edge_3_said}} 3t
