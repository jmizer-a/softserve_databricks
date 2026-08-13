# LAB 4 — Silver Layer, Data Quality & Schema Evolution (Week 4)

In this lab the goal was to build a clean and reliable silver layer, ready for analytics. I decided on using an auto loader to ingest files like in the previous lab.

## Table of contents

| File name     | Purpose                                                                                                |
|---------------|--------------------------------------------------------------------------------------------------------|
| `config`        | Project configuration and global variable definitions.                                                 |
| `generate_data` | Generates a large number of files to be ingested later.                                                |
| `auto_loader`   | Ingests the data and saves it to the bronze layer after appending metadata.                            |
| `clean_data`    | Cleans and deduplicates data before saving to silver. Implements SCD Type 1. Enables Schema Evolution. (I couldn't use `autoMerge` on the serverless compute so I used `.withSchemaEvolution()` instead. ) |
| `maintenance`   | OPTIMIZE and VACUUM operations.                                                                        |
| `table_config`  | Schema definition, Delta column mapping, liquid clustering.                                            |

## Pipeline
The main pipeline will consist of running the `auto_loader` notebook and `clean_data` notebook. The `table_config` notebook is intended to be ran once so it won't be a part of any scheduled pipeline, whereas the `maintenance` notebook should most likely be ran more frequently than the main pipeline.

## Data Contracts
Data contracts are a safer and more controlled solution as opposed to silent evolution (what I'm using in this project.) With silent evolution new colums just appear in the tables, which can potentially cause issues downstream. A data contract enforces that the incoming data meets certain criteria before it reaches the silver layer.

## Liquid Clustering vs ZORDER
Liquid clustering is the modern alternative to ZORDER. Liquid Clustering doesn't physically seperate data like classic partitioning (like ZORDER). Instead it dynamically clusters data in the background. It's less rigid than ZORDER and doesn't degrade if the distribution of data changes over time.