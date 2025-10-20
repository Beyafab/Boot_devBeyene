def get_most_common_enemy(enemies_dict):
    if len(enemies_dict)==0:
        return None
    max_count=float("-inf")
    best_enemy=None
    for name,count in enemies_dict.items():
        if count>max_count:
            max_count=count
            best_enemy=name
    return best_enemy
