# A new fight: nobody has died in it.
scoreboard objectives add ht_died deathCount
scoreboard objectives add ht_lost dummy
scoreboard objectives add ht_bitten dummy
scoreboard objectives add ht_blow dummy
scoreboard objectives add ht_struck dummy
scoreboard objectives add ht_by dummy
scoreboard objectives add ht_wall dummy
scoreboard objectives add ht_had dummy
scoreboard players set @a ht_died 0
scoreboard players reset * ht_lost
scoreboard players set beaten ht_night 0
scoreboard players set all-back ht_night 0
