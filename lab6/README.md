# LAB 6 — Gold Layer & Business Analytics (Week 6)
The goal of this laboratory was to present the data from a business perspective.

## Gold Layer
For the gold layer I created a fact table along with two dimension tables. The fact table `co2_gold_fact_co2_emissions` stores numeric metrics like total CO2, GDP, etc. It is meant to be changing often, with every new measurement. The two dimension tables that I created are respectively named `co2_gold_dim_country` and `co2_gold_dim_time`. The first one stores country names and ISO codes and the second one stores information about years, decades and centuries. Both of these tables contain data that is slowly changing. I also created an aggregation table `gold_decade_summary` that groups and aggregates the data by decades rather than years.

## Volume Drop Alert
I configured the alert to compare the current row count with the count from the previous day (using delta time travel) and based on the difference between those two values decide whether the volume dropped.

## CLS and RLS
For column-level security I created a mask that blocks the GDP column unless the user is in the `admins` group. For row-level security I made it so that non-admin users won't access rows where the country is Poland. I verified that both of these work on the dev environment by viewing the dashboard without the necessary permissions.