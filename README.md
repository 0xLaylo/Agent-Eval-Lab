# Agent-Eval-Lab

A comprehensive evaluation framework for AI agents. Test, benchmark, and improve your agent systems with reproducible scenarios.

## Features

- **Reproducible Scenarios**: Define test scenarios in code
- **Multiple Runners**: Support for LangGraph, LlamaIndex, and custom agents
- **Langfuse Integration**: Automatic trace collection and analysis
- **Web Dashboard**: Visualize evaluation results
- **CI/CD Ready**: Run evaluations in CI pipelines

## Architecture

- **evals/**: Evaluation test suites
- **scenarios/**: Reusable test scenarios
- **runners/**: Agent runner implementations
- **integrations/langfuse/**: Langfuse trace integration
- **ui/**: Web dashboard for results

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Run evaluations
python -m evals.run --scenario basic_chat

# View results
python -m ui.server
```

## Supported Frameworks

- LangGraph
- LlamaIndex
- Custom agents (via adapter pattern)

## License

MIT

