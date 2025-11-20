from nsepy import get_history

def get_stock_data(inst_name, start_date, end_date):
    try:
        data = get_history(symbol=inst_name,
                          start=start_date,
                          end=end_date)
        return data[['Open', 'High', 'Low', 'Close', 'Volume']]
    except Exception as e:
        print(f"Failed to get stock data for {inst_name}: {e}")   # f-string fix

def get_option_data(inst_name, start_date, end_date, option_type,
                    strike_price, expiry_date):
    try:
        return get_history(symbol=inst_name,
                          start=start_date,
                          end=end_date,
                          option_type=option_type,
                          strike_price=strike_price,
                          expiry_date=expiry_date)
    except Exception as e:
        print(f"Failed to get options data for {inst_name}: {e}")  # f-string fix