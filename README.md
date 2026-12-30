# Python Projects

I use this repository to learn Python by trying out small ideas and applying them to real data. Some files explore a single question, like what happens when you multiply a string by an integer. Others combine several steps, from fetching weather data to plotting temperatures.

## What's inside

| Example | What I practiced |
| --- | --- |
| [Python fundamentals](Basics/hello.py) | Functions, data structures, error handling, classes, inheritance, method chaining, and formatting with Ruff |
| [Sales analysis](Basics/sales-analysis/) | Reading a CSV with pandas, calculating line totals, and formatting currency with helper functions |
| [Paris weather](Basics/get_data.py) | Fetching daily highs and lows from Open-Meteo, plotting them with Matplotlib, and saving the data as CSV |
| [Language experiments](Tests/app.py) | Passing a variable number of arguments with `*args`, repeating strings, and escaping quotes |

## Try an example

Run the commands below from the repository root. Each example is independent. [hello.py](Basics/hello.py) is a collection of practice snippets best explored one section at a time.

### What does `multiply(2, "y", 2)` return?

```bash
python Tests/app.py
```

The first line prints `yyyy`. Multiplying `"y"` by 2 gives `"yy"`, and multiplying that string by 2 repeats it again.

### Calculate sales totals

```bash
python -m pip install pandas
cd Basics/sales-analysis
python analyzer.py
```

The script reads [sales.csv](Basics/sales-analysis/data/sales.csv) relative to the current directory. With the included data, the last line is `Grand Total: $4,749.74`.

### Plot temperatures in Paris

```bash
python -m pip install requests pandas matplotlib
cd Basics
python get_data.py
```

This example needs an internet connection. It updates the chart below and saves [the temperature data](Basics/data/paris_weather.csv) after you close both plot windows.

![Daily high and low temperatures in Paris from April 19 to 26, 2026](Basics/weather_chart.png)
