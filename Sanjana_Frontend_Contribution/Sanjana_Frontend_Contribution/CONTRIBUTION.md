# Contribution Scope

## Assigned responsibility

Sanjana's assigned area is Streamlit frontend and visualization: navigation, interactive controls, RAM-state presentation, comparison charts, decision explanations, responsive styling and demonstration flow.

## Primary review file

`app/streamlit_app.py` is the primary frontend artifact. It contains the visual theme, nine navigation sections, global dataset/algorithm/frame selectors, playback controls, cards, tables, Altair charts, score explanations and report downloads.

## Shared dependencies

`src/walkthrough.py`, all included ML adapters, agent modules, checkpoints, processed traces and CSVs are shared project dependencies. They are included only because the current frontend imports or displays them. They must not be represented as Sanjana's exclusive work.

## Authorship caution

Repository inclusion and assigned responsibility do not independently prove who originally wrote each line. Sanjana should commit only genuine documentation, tests or approved frontend changes that she personally reviews and can explain. Do not recommit identical source merely to create activity.

