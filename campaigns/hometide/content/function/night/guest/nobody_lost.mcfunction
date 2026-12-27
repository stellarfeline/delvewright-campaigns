# A new fight: nobody has died in it.
scoreboard objectives add ht_died deathCount
scoreboard objectives add ht_lost dummy
scoreboard objectives add ht_bitten dummy
scoreboard players set @a ht_died 0
scoreboard players reset * ht_lost
scoreboard players set beaten ht_night 0
scoreboard players set all-back ht_night 0
