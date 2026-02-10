def validate_input(engine_hp, cylinders, city_mpg):
    if engine_hp <= 0 or engine_hp > 1500:
        raise ValueError("Invalid engine horsepower")

    if cylinders not in range(2, 17):
        raise ValueError("Invalid cylinder count")

    if city_mpg <= 0 or city_mpg > 100:
        raise ValueError("Invalid city MPG")
