# That's an edge. 3 to go.
scoreboard objectives add ht_tell dummy
scoreboard players set whet-edge-1 ht_tell 1
schedule function {{own:tell/whet_edge_1_said}} 3t
