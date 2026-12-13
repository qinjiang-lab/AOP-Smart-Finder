# AOP-Smart-Finder

**A High-Throughput Human–AI Framework for Mapping Toxicity Mechanism Knowledge from Large-Scale Literature**

## Overview

AOP-Smart-Finder (ASF) is an open-source, LLM-assisted framework for discovering biological events and mapping their relationships from large-scale scientific literature. It provides three complementary analysis modes, supporting single-compound toxicity mechanism analysis and event-based mechanistic network discovery across different research topics.

> **Current limitation:** ASF currently runs on Windows only.

## Requirements

- **Operating System:** Windows
- **Python:** Python 3.12.8 is the recommended reference version.  
  https://www.python.org/downloads/release/python-3128/
  - During installation, make sure to select **"Add python.exe to PATH"**.
- **Literature Input:** Web of Science exported Excel files.
- **LLM Access:** A commercial LLM API key and corresponding Base URL.

## Installation and Quick Start

1. Download and extract the package to a local folder.
2. Ensure Python is installed and available in PATH.
3. Prepare your Web of Science Excel file(s) as described below.
4. Configure your LLM API access.
5. Place the Excel file(s) in the main program folder (root directory).
6. Double-click **`Run_ASF.bat`** to launch the program.
7. Follow the on-screen instructions to select an analysis mode and provide the required inputs.

The launcher provides guidance for selecting the analysis mode and entering the corresponding inputs. No special Excel file naming convention is required.

## Preparing Literature Data

ASF uses literature records exported from **Web of Science**.

To prepare your literature data:

1. Search for relevant literature in **Web of Science**.
2. Select the records you want to export.
3. Click **Export** and select **Excel** as the export format.
4. When selecting export fields, make sure to include at least:
   - Title
   - Source
   - Abstract
5. Export the records as an Excel (`.xlsx`) file.
6. Place the exported Excel file(s) directly in the main program folder (root directory).

**There is no requirement to follow a specific Excel file naming convention.** The analysis mode and relevant inputs are specified interactively when running the program through `Run_ASF.bat`.

### Merging Large Web of Science Exports

Web of Science allows exporting a maximum of 1,000 records per batch. A utility is provided to merge multiple exported files.

1. Export literature records in batches (e.g., 1–1000, 1001–2000, etc.) using the **Export → Excel** option.
2. Place all exported Excel files in the **`merge`** folder.
3. Double-click **`Run_merge.bat`**.
4. Enter a name for the merged file.
5. The merged file will be saved in the **`merge`** folder.
6. Move the merged file to the main program folder (root directory).
7. Double-click **`Run_ASF.bat`** and follow the on-screen instructions.

For datasets containing no more than 1,000 records, simply place the exported Excel file in the main program folder and launch the program.

## LLM API Configuration

ASF relies on commercial LLM APIs for literature screening and analysis. A valid API key and corresponding Base URL are required before processing can begin.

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

### API Usage and Costs

**Important: ASF is not free to run.**

It relies on commercial LLM APIs, which charge users based on usage. Costs depend on the selected model, number of API calls, and volume of literature being processed. Large-scale analysis using high-end models may incur substantial expenses.

As a rough reference, processing **10,000 literature abstracts** for initial screening and extracting event relationships from **1,000 selected articles** using the `deepseek-flash` model is estimated to cost approximately **$15–$20 USD** under the tested configuration. Actual costs may vary depending on model pricing and usage.

Please check your API provider's pricing and rate limits before running the software. Monitor your API usage and billing dashboard, and select models and settings according to your budget.

**Users are solely responsible for all API costs incurred through their use of ASF.** The software author does not cover these charges and is not responsible for unexpected API bills. Use the software at your own discretion.

## Running the Analysis

Double-click **`Run_ASF.bat`** to start the program.

The launcher provides on-screen guidance for selecting the analysis mode and entering the required information. Follow the prompts to configure and start your analysis.

During execution, the program will prompt you to specify the number of concurrent threads. The default is **20**.

Adjust this setting according to the rate limits and concurrency restrictions of your selected LLM provider.

## Analysis Modes

ASF provides three analysis modes for different research needs. Select the desired mode when prompted by the program.

### Mode 1: Single-Compound Mode

Extracts toxicity mechanisms from literature involving exposure to a single compound alone.

- **Input:** Chemical name.
- **Optional:** Additional requirements specifying particular toxicity mechanisms or biological processes of interest. Leave blank for unrestricted analysis.

### Mode 2: Predefined-Event Mode

Starts from a user-defined set of biological events, identifies relationships among them, and expands the network by adding relevant upstream and downstream events.

- **Input:** A predefined set of biological events describing the research topic.

### Mode 3: Mini Mode (Special Mode 2)

Extracts relationships only among the user-defined biological events, without adding extra upstream or downstream events.

- **Input:** A predefined set of biological events describing the research topic.
- **Advantage:** Very low API cost, suitable for focused analysis of specific event sets.

## Notes

- The quality and coverage of the initial Web of Science search query strongly influence the final analysis results.
- The number of concurrent threads should be adjusted according to your API provider's rate limits.
- Carefully review and manually curate the generated mechanistic networks before drawing scientific conclusions.

## Network Visualization and Analysis

The generated **`AOP_network.xlsx`** file can be imported directly into **Cytoscape** for network visualization and analysis. It provides a convenient way to explore biological events and their relationships, with hyperlinks to the original literature for evidence verification and further investigation.
