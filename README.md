# local-vs-cloud-llm-roi-lite

Minimal, zero-dependency Python CLI snippet to compare monthly Cloud LLM API spend against local hardware investment and estimate the break-even timeline.

> **Need multi-model presets, electricity cost modeling & interactive charts?**  
> Try the zero-install browser interface on **[AIANDIA Cloud vs. Local AI ROI Calculator](https://www.aiandia.com/en/applications/comparateur-roi-api-cloud-ia-locale/)**.

## Quick Start

```bash
python roi_calculator.py --daily-requests 200 --in-tokens 800 --out-tokens 400 --in-rate 1.0 --out-rate 3.0 --hardware-cost 1200 --monthly-power 15
