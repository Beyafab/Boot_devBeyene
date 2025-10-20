def take_magic_damage(health, resist, amp, spell_power):
    max_damage=(spell_power*amp)-resist
    new_health=health-max_damage
    return new_health