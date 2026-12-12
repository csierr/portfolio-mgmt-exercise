## Exercise

This is an exercise developed by me based on the following instructions

> - You’re building a portfolio management module, part of a personal investments and trading app
> - Construct a simple Portfolio class that has a collection of Stocks
> - Assume each Stock has a “Current Price” method that receives the last available price. Also, the Portfolio class has a collection of “allocated” Stocks that represents the distribution of the Stocks the Portfolio is aiming (i.e. 40% META, 60% APPL)
> - Provide a portfolio rebalance method to know which Stocks should be sold and which ones should be bought to have a balanced Portfolio based on the portfolio’s allocation
> - Add documentation/comments to understand your thinking process and solution
> - If you use LLMs that’s ok, but you must share the conversations

---

## Implementation

For this I created a Stock and Portfolio classes in Python with its needed attributes. I included the Stock's method to return the price. As in real life the price is dynamic it makes sense to have a function that returns the price per stock, probably via an external API that provides this information in real time, but for the implementation it's a dummy function that just returns the attribute.

For the aimed stock distribution I considered it to be a dictionary, with each key-value pair being a specific stock with its desired percentage in the portfolio. This is an assumption I made to develop the exercise and in which my logic relies on. I also, for simplicity, assumed the quantity of actions to be an integer, for sure it's a float in real life and it should be considered accordingly.

For the implementation I thought the problem based on a two stock example as it was mentioned in the instructions:

* Actual stocks e.g. `[Stock("A", 10, 1000), Stock("B", 50, 500)]`
* Aimed stock distribution e.g. `{"A": 0.9, "B": 0.1}`

So I have 10 "A" stocks for $1000 CLP each (Total $10000) and 50 "B" stocks for $500 each (Total $25000), resulting in a total portfolio value of $35000 CLP. This results in percentages of A and B of respectively 10000/35000 and 25000/35000.

If I want my percentage values to be 0.9 and 0.1, I need to propose the following

```text
(1000 * A_desired_stock_quantity) / portfolio_value = 0.9

(500  * B_desired_stock_quantity) / portfolio_value = 0.1
```

Which results in

```text
A_desired_stock_quantity = (0.9 * portfolio_value)/1000

B_desired_stock_quantity = (0.1 * portfolio_value)/500
```

Considering the initial amount of each stock, to determine the amount to be sold or bought is

```text
X_A = A_desired_stock_quantity - A_actual_stock_quantity = A_desired_stock_quantity - 10

X_B = B_desired_stock_quantity - B_actual_stock_quantity = B_desired_stock_quantity - 50
```

If the result is negative is to sell, and if it's positive it's to buy. That's my solution to the exercise. For sure it can be improved but I tried to keep it simple based on the expected time to be spent on the task :)

At the end I added the case I based on as a health check during development that allowed me to catch some errors when writing.

## Use of LLMs

For use of LLMs here I attach my Claude conversation, which was pretty short. I currently have not renewed my personal plan and only have the one I use for work on another computer, so for this I limited myself to search and refresh some concepts at Geeks4Geeks for fun and to feel different, but I use Claude Code on a daily basis for my development tasks at work as a Software/ML Engineer. 

In this case from the chat I only asked for some context and deepen into the problem itself, and a final review of my implementation, I attach the conversation in the repository in the file `claude_chat.txt`.
