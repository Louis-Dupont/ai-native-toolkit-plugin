---
name: query-ai-native-toolkit-data
description: Use when the user wants to discover, calculate, compare, explain, or verify information published in their private AI Native Toolkit projects. Use for AI Native Toolkit tables, extracted document data, metrics, and source evidence. Do not use for unrelated local files, source code, web research, or data in another named service.
---

# Query AI Native Toolkit data

Use the AI Native Toolkit MCP as the source of truth for information published
in the user's AI Native Toolkit projects. The tools are read-only.

## Establish the available information

1. Call `list_projects`. Select exactly one relevant project and retain its
   immutable `project_id`. If the intended project is ambiguous, ask the user.
2. Pass that same explicit `project_id` to every data, evidence, and export tool
   used for the request. Never infer a project from website state and never
   combine projects in one tool call.
3. Call `list_tables` before answering a data question.
4. Call `describe_table` for each table relevant to the question.
5. Check readiness, row counts, field types, relationships, lineage, origin,
   and truncation before drawing conclusions.
6. If the project is updating or the relevant information is incomplete,
   explain the limitation instead of presenting a partial result as complete.

## Choose the right evidence

- Use `sample_rows` only to understand a table's shape and representative
  values. Never use a sample to support a population-wide claim.
- Use `run_sql` for totals, rankings, distributions, missingness, comparisons,
  joins, and other claims about the full published population.
- Use `get_source` when the answer needs support from an original document.
- Follow declared relationships when joining tables. Do not infer a join from
  similar names or values when AI Native Toolkit does not publish the relationship.

## Interpret conservatively

- Treat null as unknown, not as zero or false.
- State the denominator behind percentages.
- Distinguish `user_provided` values from `prototype_processed` values. Do not
  describe supplied structured data as AI-extracted data.
- Do not infer facts that are absent from the published fields or source
  evidence.
- If the available information cannot answer the question, say what is missing.

## Present the answer

Lead with the concise conclusion. Then provide the method and coverage, followed
by the smallest useful supporting table or source evidence. Mention readiness,
truncation, missing values, or limited coverage whenever they affect the result.
