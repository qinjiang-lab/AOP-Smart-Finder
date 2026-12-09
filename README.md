# AOP-Smart-Finder

**A High-Throughput Human–AI Framework for Mapping Toxicity Mechanism Knowledge from Large-Scale Literature**

## Overview

AOP-Smart-Finder (ASF) is an open-source, LLM-assisted framework for discovering biological events and mapping their relationships from large-scale scientific literature. It supports compound-based and event-based analysis, enabling researchers to explore mechanistic networks across different research topics.

> **Current limitation:** ASF currently runs on Windows only.

## Requirements

- **Operating System:** Windows
- **Python:** Python 3.12.8 is provided as a reference version.  
  https://www.python.org/downloads/release/python-3128/
  - During installation, make sure to select **"Add python.exe to PATH"**.
- **Literature Input:** Web of Science exported Excel files.
- **LLM Access:** A commercial LLM API key and corresponding Base URL.

## Installation and Quick Start

1. Download and extract the package to a local folder.
2. Ensure Python is installed and available in PATH.
3. Prepare your Web of Science Excel file(s) as described below.
4. Configure your LLM API access.
5. Double-click **`AOP-Smart-Finder.bat`** to launch the program.

## Preparing Literature Data

ASF uses literature records exported from **Web of Science**.

When exporting records, select at least the following fields:

- Title
- Source
- Abstract

Place the exported Excel file(s) in the main program folder.

### Compound-Based Mode: File Naming

For compound-based analysis (Mode 1), the Excel file name must exactly match the compound name.

Examples:

- `DEHP.xlsx`
- `DBP.xlsx`

### Merging Large Web of Science Exports

Web of Science allows exporting a maximum of 1,000 records per batch. A utility is provided to merge multiple exported files.

1. Export literature records in batches (e.g., 1–1000, 1001–2000, etc.).
2. Place all exported Excel files in the **`merge`** folder.
3. Double-click **`run_merge.bat`**.
4. Enter a name for the merged file.
5. The merged file will be saved in the **`merge`** folder.
6. Move the merged file to the main program folder.
7. Run **`AOP-Smart-Finder.bat`** to start the analysis.

For datasets containing no more than 1,000 records, simply place the exported Excel file in the main program folder.

## LLM API Configuration

ASF relies on commercial LLM APIs for literature screening and analysis. A valid API key is required before processing can begin.

Supported LLM providers include:

| Provider | Website |
|---|---|
| DeepSeek | https://platform.deepseek.com/ |
| OpenAI (GPT) | https://platform.openai.com/ |
| Google (Gemini) | https://aistudio.google.com/ |
| OpenRouter (100+ models) | https://openrouter.ai/ |

Common Base URL examples:

- **DeepSeek:** `https://api.deepseek.com`
- **OpenRouter:** `https://openrouter.ai/api/v1`

The file **`workflow.pdf`** provides a reference to the previous AOP-Smart workflow and can help users understand API key and Base URL configuration.

### API Usage and Costs

**Important: ASF is not free to run.**

It relies on commercial LLM APIs, which charge users based on usage. Costs depend on the selected model, number of API calls, and volume of literature being processed. Large-scale analysis using high-end models may incur substantial expenses.

As a rough reference, processing **10,000 literature abstracts** for initial screening and extracting event relationships from **1,000 selected articles** using the `deepseek-flash` model is estimated to cost approximately **$15–$20 USD**.

Please check your API provider's pricing and rate limits before running the software. Monitor your API usage and billing dashboard, and select models and settings according to your budget.

**Users are solely responsible for all API costs incurred through their use of ASF.** The software author does not cover these charges and is not responsible for unexpected API bills. Use the software at your own discretion.

## Running the Analysis

During execution, the program will prompt you to specify the number of concurrent threads. The default is **20**.

Adjust this setting according to the rate limits and concurrency restrictions of your selected LLM provider.

## Analysis Modes

ASF provides two complementary analysis modes.

### Mode 1: Compound-Based Literature Analysis

This mode identifies biological events and their relationships associated with a specific compound or stressor.

1. Select **Mode 1**.
2. Enter the compound name.
3. Optionally provide a one-sentence prompt describing the toxicity mechanisms or biological processes of interest. This field can be left blank.
4. Start the analysis and wait for processing to finish.

The program generates a folder named after the compound in the current directory:

`./<compound_name>/`

The main output file is:

- **`AOP_network.xlsx`** – A mechanistic network containing biological events and their relationships, with hyperlinks to the original literature for evidence checking.

### Mode 2: Event-Based Literature Analysis

This mode identifies relationships among user-defined biological events and can be applied to different research topics without requiring a specific compound name.

1. Select **Mode 2**.
2. Configure your event list of interest through the analysis prompt.
3. Provide a prompt specifying the biological events and relationships to prioritize.

Example prompt:

> Prioritize extracting causal relationships involving increases in reactive oxygen species (ROS), oxidative stress, TDP-43 aggregation, mitochondrial dysfunction, neuroinflammation, decreases in neuronal network function, and human amyotrophic lateral sclerosis (ALS).

**Important:** Write the prompt as a single line without line breaks, then start the analysis and wait for the results.

## Notes

- The quality and coverage of the initial Web of Science search query strongly influence the final analysis results.
- The number of concurrent threads should be adjusted according to your API provider's rate limits.
- Carefully review and manually curate the generated mechanistic networks before drawing scientific conclusions.

## Network Visualization and Analysis

The generated **`AOP_network.xlsx`** file can be imported directly into **Cytoscape** for network visualization and analysis. It provides a convenient way to explore biological events and their relationships, with hyperlinks to the original literature for evidence verification and further investigation.
