# 🛡 AI-Driven Incident Prevention & Self-Healing Platform

## Overview
This project is a real-time system that monitors application logs and metrics,
predicts incidents before outages occur, and safely performs automated
self-healing actions with clear explanations.

## Problem Statement
Traditional monitoring systems are reactive. This project predicts failures
early and reduces downtime through intelligent automation.

## Architecture
Fake Service → Kafka → Stream Processor → AI Risk Engine → Decision Engine → Executor → Dashboard

## Tech Stack
- Python
- Kafka (Redpanda)
- scikit-learn
- Docker
- Streamlit

## How to Run
```bash
docker-compose up -d
python model/train_model.py
python stream_processor/processor_with_executor.py
python fake_service/producer.py
