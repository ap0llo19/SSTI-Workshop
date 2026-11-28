# Breaking Python Templates: From Injection to Exploitation

A hands-on workshop introducing **Server-Side Template Injection (SSTI)** in Python web applications using Flask and Jinja2.

The workshop combines a guided demonstration with a self-paced challenge, covering the fundamentals of template injection and its potential impact on server-side applications.

## Workshop objectives

- Understand how template engines work and how SSTI vulnerabilities arise.
- Identify template injection points and recognize template engine behavior.
- Explore accessible application data and Python objects.
- Understand how SSTI can lead to information disclosure and server-side command execution.
- Apply the knowledge gained during the workshop to a practical challenge.

## Workshop labs

### 1. SSTI Playground — Guided demonstration

An intentionally vulnerable Flask application used during the workshop. It provides both safe and vulnerable template rendering implementations, allowing you to compare their behavior and follow the concepts introduced in the presentation.

- [Setup instructions](ssti-playground/README.md)
- [Walkthrough](ssti-playground/WALKTHROUGH.md)

### 2. DevForge — Self-paced challenge

A standalone challenge designed to reinforce the concepts covered during the workshop. Apply what you have learned to a more realistic web application and work towards the challenge objective at your own pace.

- [Challenge files](devforge/)

## Prerequisites

- Basic knowledge of Python and web applications.
- Docker (recommended), or Python 3 with virtual environment support.

Follow the setup instructions provided in each lab directory.

## Disclaimer

> [!WARNING]
> The applications in this repository are intentionally vulnerable and are provided for educational purposes only. Run them in an isolated local environment and do not expose them to public networks. Only test systems you own or have explicit permission to assess.
