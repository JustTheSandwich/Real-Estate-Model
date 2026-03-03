CREATE TABLE zip_prices (
    zip_code VARCHAR(10),
    date DATE,
    zhvi NUMERIC,
    PRIMARY KEY (zip_code, date)
);

CREATE TABLE macro_indicators (
    date DATE PRIMARY KEY,
    mortgage_rate NUMERIC,
    fed_funds_rate NUMERIC,
    inflation_rate NUMERIC,
    unemployment_rate NUMERIC
);

CREATE TABLE demographics (
    zip_code VARCHAR(10),
    year INT,
    population INT,
    median_income NUMERIC,
    PRIMARY KEY (zip_code, year)
);

CREATE INDEX IF NOT EXISTS idx_zip_date ON zip_prices(zip_code, date);
CREATE INDEX IF NOT EXISTS idx_macro_date ON macro_indicators(date);
CREATE INDEX IF NOT EXISTS idx_demo_zip_year ON demographics(zip_code, year);