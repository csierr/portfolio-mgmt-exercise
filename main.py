class Stock:

    def __init__(self, ticker, quantity, price):
        """
        Instance attributes (ticker, quantity and price for simplicity)
        """
        self.ticker   = ticker 
        self.quantity = quantity 
        self.price    = price      

    def current_price(self):
        """
        Receives last available price (assuming it receives price and saves it)
        """
        return self.price

class Portfolio:

    def __init__(self, stocks, allocated_stocks):
        """
        Instance attributes (stock of collection and allocated stocks)
        """
        self.stocks           = stocks           # Actual stocks      e.g. [Stock("A", 10, 1000), Stock("B", 50, 500)]   
        self.allocated_stocks = allocated_stocks # Aimed distribution e.g. {"A": 0.9, "B": 0.1}

    def rebalance(self):
        """
        Calculates stocks that should be sold/bought to have a balanced Portfolio based on the portfolio's allocation
        Does some sanity checks but it can be improved in a more granular way
        """

        if abs(sum(self.allocated_stocks.values()) - 1) > 1e-9:
            raise ValueError("Allocation must sum to 1 (100%)")

        check_missing_price = set(self.allocated_stocks) - {stock.id for stock in self.stocks}
        if check_missing_price:
            raise ValueError(f"Missing price for: {check_missing_price}")
        
        sell_or_buy = {}
        portfolio_value = sum(stock.quantity*stock.current_price() for stock in self.stocks)

        for stock in self.stocks:
            aimed_stock_pct       = self.allocated_stocks.get(stock.ticker, 0)
            aimed_stock_qty       = (aimed_stock_pct*portfolio_value)/stock.current_price()
            sell_or_buy[stock.id] = aimed_stock_qty - stock.quantity

        return sell_or_buy # Negative = selling, Positive = buying

if __name__ == "__main__":
    portfolio = Portfolio(
        stocks=[Stock("A", 10, 1000), Stock("B", 50, 500)],
        allocated_stocks={"A": 0.9, "B": 0.1},
    )
    print(portfolio.rebalance())