# smolagents-multi-agent-assistant

Make sure Ollama is installed and a model is pulled.

Example:

ollama pull gemma3:4b

You may replace the model with any Ollama-supported model.

# SmolAgents Multi-Agent Assistant

A simple multi-agent AI assistant built using SmolAgents and Ollama.

## Features

* Web Research Agent

  * Searches the web using DuckDuckGo
  * Collects and summarizes information

* Vision Agent

  * Analyzes images using a local vision model
  * Generates detailed image descriptions

* Writer Agent

  * Creates reports
  * Saves reports into text files

* Manager Agent

  * Delegates tasks to specialized agents
  * Combines results into a final response

## Tech Stack

* Python
* SmolAgents
* Ollama
* LiteLLM
* DuckDuckGo Search

## Installation

Clone the repository:

git clone <repository-url>

Install dependencies:

pip install -r requirements.txt

Install and start Ollama.

Pull a model:

ollama pull gemma3:4b

## Usage

Run the application:

python main.py

Enter a task such as:

* Research the latest AI trends
* Analyze an image
* Save a report about machine learning

The manager agent will automatically choose the appropriate agent and return the final result.

## Project Structure

* Research Agent
* Vision Agent
* Writer Agent
* Manager Agent

## Future Improvements

* PDF report generation
* Memory support
* More specialized agents
* RAG integration with ChromaDB
* Web UI using Streamlit or Gradio
