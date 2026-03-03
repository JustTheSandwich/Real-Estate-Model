Overview
	
	This project is a real estate analytics and prediction system designed to model the behavior of the 
	housing market. The data is retrieved using SQL queries and the Python model uses econometric 
	and statistical learning techniques to make accurate predictions.
	
	  The system integrates the following:
		- Zillow ZIP-Level Home Price Index Data
		- FREED Macroeconomic Indicators
		- U.S. Census Demographic Data

	The combination of econometric regression modeling, logistic risk classification, and statistical 
	diagnosis reveals relations between the features. The model created will be useful for assessing 
	potential risk and appreciation of property investments for both individuals and corporations.

Implantation

	Database Layer:
		- schema.sql – Defines relational tables
			zip_prices: Monthly ZIP-Level Home Values
			macro_indicators: Macroeconomic Time Series
			demographics: ZIP-Level Census Indicators
		- db_connection.py – Creates SQL engine for reuse
		- load_data.py – Handles full ETL processing
			Creates tables by loading Zillow, FRED Macroeconomic, and Census data
		- queries.py – Contains SQL data retrieval functions; All queries are parameterized
			Data Collection Layer:
		- zillow_loader.py – Downloads Zillow Public CSV
			Filters specifically data for the Dallas-Fort Worth metroplex
		- fred_loader.py – Pulls data using FRED API
			Retrieves 30-year mortgage rates, federal funds rate, Texas unemployment rate, and 
				CPI (Converted Inflation Rate); Stored in macro_indicators
		- census_loader.py – Pulls data using Census ACS API
			Retrieves total population and median household income; Stored in demographics

	Modeling Layer:
		- dataset_builder.py – Feature engineering; ZIP-Level price growth, real mortgage rate,
			income-to-price ratio, and composite macroeconomic risk index
		- econometric_model.py – OLS regression and price_growth calculation
			Outputs model summary, coefficients, and statistical significance
		- risk_model.py – Logistic regression risk classifier
			Outputs logit summary and risk probability structure
		- disgnostics.py – Advanced statistical validation
			- Regression Diagnostics: R-squared, Durbin-Watson, Breusch-Pagan, 
				Normality, and Multicollinearity in residual plots
			- Logistic Diagnostics: Confusion matrix, AUC graph, and ROC curve
			
	main.py – When executed the code pulls the modeling dataset from SQL, builds the features, and 
	runs price regression and risk classification.

Development

	This model was built as a structured framework for analyzing and predicting real estate market 
	behavior using a combination of ZIP-Level housing price data, macroeconomic indicators, and 
	census demographic data. It emphasizes economic reasoning and statistical diagnostics to 
	provide insight into the risk behind and speculative growth of real estate investments.
