from scraper import collect_data, export_csv

from data_cleaning import rating_data, price_data

from visualization import generate_chart

# collect data
data = collect_data()
# all collected data result
export_csv(data)

rated_data = rating_data(data)
price = price_data(data)

generate_chart(rated_data, "Rating Distribution", "Rating")

generate_chart(price, "Price Distribution", "Price Range")