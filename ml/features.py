def build_text_features(df):
    texts = []
    for _, row in df.iterrows():
        text = (
            f"{row.Make} {row.Model} "
            f"engine horsepower {row.engine_hp} "
            f"{int(row.cylinders)} cylinders "
            f"transmission {row.transmission} "
            f"city mileage {row.city_mpg} "
            f"highway mileage {row.highway_mpg}"
        )
        texts.append(text)
    return texts
