# generate result for data
def rating_data(data):

    # rating result
    rating_count = {}

    for book in data:

        rating = book["rating"]

        rating_count[rating] = (
            rating_count.get(rating, 0) + 1
        )

    # new list for result
    result = []

    for rating, count in rating_count.items():

        result.append({
            "name": rating,
            "count": count
        })

    # sort the word
    RATING_ORDER = {
        "One": 1,
        "Two": 2,
        "Three": 3,
        "Four": 4,
        "Five": 5
    }

    result.sort(
        key=lambda x: RATING_ORDER[x["name"]]
    )

    return result

def price_data(data):

    # price result
    price_count = {}

    for book in data:

        price = book["price"]

        # price_count[price] = (
        #     price_count.get(price, 0) + 1
        # )
        if price <= 10:
            price_count["0-10"] = (price_count.get("0-10",0) + 1)
        elif price <= 20:
            price_count["10-20"] = (price_count.get("10-20",0) + 1)
        elif price <= 30:
            price_count["20-30"] = (price_count.get("20-30",0) + 1)
        elif price <= 40:
            price_count["30-40"] = (price_count.get("30-40",0) + 1)
        else:
            price_count["40+"] = (price_count.get("40+",0) + 1)

    # new list for result
    result = []

    for price, count in price_count.items():

        result.append({
            "name": price,
            "count": count
        })
    
    PRICE_ORDER = {
        "0-10": 1,
        "10-20": 2,
        "20-30": 3,
        "30-40": 4,
        "40+": 5
    }

    result.sort(
        key=lambda x: PRICE_ORDER[x["name"]]
    )

    return result