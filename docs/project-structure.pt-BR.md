# Estrutura do Projeto

[🇺🇸 English](project-structure.en.md) · [🇧🇷 Português](project-structure.pt-BR.md) · [🇪🇸 Español](project-structure.es.md)

Este documento descreve a estrutura atualmente versionada no repositório. Diretórios planejados não são apresentados como se já existissem.

## Mapa atual do repositório

```text
python-study-guide/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   ├── workflows/
│   │   └── quality-checks.yml
│   ├── pull_request_template.md
│   ├── pull_request_template.pt-BR.md
│   └── pull_request_template.es.md
├── .gitignore
├── AGENTS.md
├── AUTHORS.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── requirements-assessment.txt
├── requirements-external.txt
├── SECURITY.md
├── SUPPORT.md
├── assets/
├── comments-and-documentation/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-comments/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── business_rule_comments.py
│   │       ├── unnecessary_comments.py
│   │       └── useful_comments.py
│   ├── 02-docstrings/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── class_docstrings.py
│   │       ├── function_docstrings.py
│   │       └── inspect_docstrings.py
│   ├── 03-meaningful-names/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── booleans_and_units.py
│   │       ├── refactor_for_intent.py
│   │       └── vague_and_clear_names.py
│   ├── 04-task-markers/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── actionable_markers.py
│   │       ├── scan_markers.py
│   │       └── temporary_workaround.py
│   ├── 05-comments-vs-logging/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── application_and_library_logging.py
│   │       ├── comments_vs_logging.py
│   │       └── logging_levels.py
│   └── 06-pep8-and-readability/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── imports_and_names.py
│           ├── readable_layout.py
│           └── refactor_for_readability.py
├── collections/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-list-creation-and-indexing/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── list_basics.py
│   │       └── list_slicing.py
│   ├── 02-modifying-lists-and-methods/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── list_copying.py
│   │       ├── list_methods.py
│   │       └── list_mutation.py
│   ├── 03-tuples-and-immutability/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── tuple_basics.py
│   │       ├── tuple_mutable_item.py
│   │       └── tuple_unpacking.py
│   ├── 04-dictionaries-keys-and-values/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── dictionary_basics.py
│   │       ├── dictionary_mutation.py
│   │       └── dictionary_views.py
│   ├── 05-sets-and-unique-values/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── set_basics.py
│   │       ├── set_mutation.py
│   │       └── set_operations.py
│   └── 06-choosing-the-right-collection/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── collection_models.py
│           ├── collection_tradeoffs.py
│           └── study_workspace.py
├── docs/
│   ├── adr/
│   ├── specs/
│   ├── ai-assisted-development/
│   ├── localized/
│   ├── learning-path.en.md
│   ├── learning-path.pt-BR.md
│   ├── learning-path.es.md
│   ├── project-structure.en.md
│   ├── project-structure.pt-BR.md
│   ├── project-structure.es.md
│   ├── roadmap.en.md
│   ├── roadmap.pt-BR.md
│   └── roadmap.es.md
├── errors-files-and-modules/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-try-except-else-finally/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── parse_integer.py
│   │       ├── safe_divide.py
│   │       └── trace_try_else_finally.py
│   ├── 02-raise-and-custom-exceptions/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── custom_exception.py
│   │       ├── exception_chaining.py
│   │       └── validate_score.py
│   ├── 03-open-and-with/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── append_text.py
│   │       ├── handle_missing_file.py
│   │       └── write_and_read_text.py
│   ├── 04-txt-csv-and-json/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── csv_records.py
│   │       ├── handle_invalid_json.py
│   │       ├── json_document.py
│   │       └── text_records.py
│   └── 05-imports-modules-and-packages/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── grade_tools.py
│           ├── import_standard_library.py
│           ├── main_guard.py
│           ├── module_demo.py
│           ├── package_demo.py
│           └── study_tools/
│               ├── __init__.py
│               └── formatting.py
├── exercises/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   └── problem-solving/
│       ├── exercise-index.json
│       ├── expansion-index.json
│       ├── ascii-digit-counter/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── binary-insertion-index/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── binary-target-range/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── clamp-value/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── debug-negative-window/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── debug-positive-count/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── descending-insertion-sort/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── first-repeated-label/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── has-duplicate/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── inventory-reconciliation/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── label-counts/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── linear-first-index/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── literal-palindrome/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── longest-distinct-substring/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── merge-inventory/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── merge-sorted-lists/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── most-frequent-label/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── recursive-factorial/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── recursive-flatten/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── recursive-power/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── refactor-score-summary/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── refactor-shipping-fee/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── sorted-pair-multiplicity/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── sum-digits/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── timed-longest-streak/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── timed-threshold-count/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── total-short-lengths/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── unique-in-order/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       ├── unordered-pair-count/
│       │   ├── README.md
│       │   ├── README.pt-BR.md
│       │   ├── README.es.md
│       │   ├── exercise.json
│       │   ├── starter.py
│       │   ├── solution.py
│       │   └── test_solution.py
│       └── vowel-counter/
│           ├── README.md
│           ├── README.pt-BR.md
│           ├── README.es.md
│           ├── exercise.json
│           ├── starter.py
│           ├── solution.py
│           └── test_solution.py
├── external-libraries/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-pandas/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── csv_pipeline.py
│   │       ├── dataframe_basics.py
│   │       ├── filter_and_assign.py
│   │       ├── groupby_summary.py
│   │       └── merge_tables.py
│   ├── 02-openpyxl/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── load_and_iterate.py
│   │       ├── styled_report.py
│   │       ├── table_and_validation.py
│   │       ├── workbook_basics.py
│   │       └── write_only_export.py
│   ├── 03-requests/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── get_with_query.py
│   │       ├── http_error_handling.py
│   │       ├── post_json.py
│   │       ├── session_defaults.py
│   │       └── stream_download.py
│   └── 04-pytest/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── assertions_and_parametrize.py
│           ├── capture_output_and_logs.py
│           ├── exceptions_and_warnings.py
│           ├── fixtures_and_tmp_path.py
│           └── monkeypatch_environment.py
├── functions/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-defining-and-calling-functions/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── define_and_call.py
│   │       ├── execution_order.py
│   │       └── repeated_calls.py
│   ├── 02-parameters-and-arguments/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── book_details.py
│   │       ├── greet_people.py
│   │       └── score_status.py
│   ├── 03-return-values/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── calculate_total.py
│   │       ├── classify_score.py
│   │       └── find_first_even.py
│   ├── 04-scope/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── local_and_global_names.py
│   │       ├── separate_function_calls.py
│   │       └── shadowing_names.py
│   ├── 05-type-hints/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── annotated_greeting.py
│   │       ├── collection_summary.py
│   │       └── runtime_does_not_enforce.py
│   ├── 06-default-values/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── greet_with_style.py
│   │       ├── safe_list_default.py
│   │       └── shipping_quote.py
│   ├── 07-args-and-kwargs/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── calculate_average.py
│   │       ├── describe_session.py
│   │       └── display_settings.py
│   ├── 08-functions-working-together/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── build_score_report.py
│   │       ├── build_study_summary.py
│   │       └── prepare_greeting.py
│   └── 09-data-flow-between-functions/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── build_learning_report.py
│           ├── rebinding_and_mutation.py
│           └── trace_score_pipeline.py
├── getting-started/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-install-python/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 02-configure-vscode/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 03-run-your-first-program/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── first_program.py
│   ├── 04-virtual-environments/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 05-packages-and-dependencies/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   └── 06-git-and-version-control/
│       ├── README.md
│       ├── README.pt-BR.md
│       └── README.es.md
├── fundamentals/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-how-python-runs-a-program/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── hello_world.py
│   ├── 02-print-and-input/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── interactive_greeting.py
│   │       └── output_basics.py
│   ├── 03-variables-and-naming/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── learning_profile.py
│   │       └── variable_basics.py
│   ├── 04-built-in-data-types/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── same_looking_values.py
│   │       └── value_catalog.py
│   ├── 05-type-and-isinstance/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── check_type_families.py
│   │       └── inspect_types.py
│   └── 06-type-conversion/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── conversion_basics.py
│           └── conversion_surprises.py
├── interviews/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── interview-index.json
│   ├── questions/
│   └── mocks/
│       ├── mock-index.json
│       ├── mock.junior-30.json
│       ├── mock.mid-45.json
│       └── mock.senior-60.json
├── manual-programming-practices/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-manual-coding-and-debugging/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 02-specification-driven-development/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 03-test-driven-development/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── reading_progress.py
│   │       └── test_reading_progress.py
│   └── 04-professional-workflow/
│       ├── README.md
│       ├── README.pt-BR.md
│       └── README.es.md
├── practical-projects/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-expense-tracker/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── demo.py
│   │   ├── expense_tracker.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       └── test_expense_tracker.py
│   ├── 02-grade-calculator/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── demo.py
│   │   ├── grade_calculator.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       └── test_grade_calculator.py
│   ├── 03-user-registration/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── demo.py
│   │   ├── user_registration.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       └── test_user_registration.py
│   ├── 04-csv-analyzer/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── csv_analyzer.py
│   │   ├── demo.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       └── test_csv_analyzer.py
│   ├── 05-report-generator/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── demo.py
│   │   ├── report_generator.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       └── test_report_generator.py
│   ├── 06-file-organizer/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── demo.py
│   │   ├── file_organizer.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       ├── test_atomic_move.py
│   │       └── test_file_organizer.py
│   ├── 07-fictional-reconciliation-workflow/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   ├── demo.py
│   │   ├── reconciliation.py
│   │   └── tests/
│   │       ├── conftest.py
│   │       ├── test_decimal_precision.py
│   │       ├── test_reconciliation.py
│   │       └── test_text_safety.py
│   └── 08-simulated-automation-flow/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       ├── automation_flow.py
│       ├── demo.py
│       └── tests/
│           ├── conftest.py
│           └── test_automation_flow.py
├── problem-solving-and-live-coding/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-problem-solving-fundamentals/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── study_minutes.py
│   ├── 02-constraints-and-edge-cases/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── capacity.py
│   ├── 03-algorithmic-complexity/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── operation_counts.py
│   ├── 04-recursion/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── recursive_sum.py
│   ├── 05-searching-algorithms/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── search.py
│   ├── 06-sorting-algorithms/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── sort.py
│   ├── 07-problem-solving-patterns/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── patterns.py
│   ├── 08-strings-and-numbers/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 09-collections/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 10-functions-and-recursion/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 11-searching-and-sorting/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 12-algorithms-and-complexity/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 13-debugging-challenges/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 14-refactoring-challenges/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 15-mixed-challenges/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   └── 16-timed-live-coding/
│       ├── README.md
│       ├── README.pt-BR.md
│       └── README.es.md
├── program-flow/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-conditions-comparisons-and-boolean-logic/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── boolean_logic.py
│   │       ├── comparison_results.py
│   │       └── truth_values.py
│   ├── 02-if-elif-and-else/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── basic_if.py
│   │       ├── if_elif_else.py
│   │       └── independent_conditions.py
│   ├── 03-match-and-case/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── literal_and_or_patterns.py
│   │       ├── mapping_patterns_and_guards.py
│   │       └── sequence_patterns.py
│   ├── 04-for-loops-and-iteration/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── collection_iteration.py
│   │       ├── dictionary_iteration.py
│   │       └── filter_and_collect.py
│   ├── 05-range-enumerate-and-zip/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── enumerate_positions.py
│   │       ├── range_progressions.py
│   │       └── zip_parallel_iteration.py
│   ├── 06-while-loops-and-state-driven-repetition/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── countdown_state.py
│   │       ├── doubling_until_limit.py
│   │       └── study_target.py
│   ├── 07-break-continue-and-loop-else/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── break_search.py
│   │       ├── continue_filtering.py
│   │       └── loop_else_search.py
│   └── 08-choosing-and-combining-program-flow/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── search_with_position.py
│           ├── select_and_classify.py
│           └── state_driven_workflow.py
├── quizzes/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── quiz-index.json
│   └── questions/
│       ├── quiz.absolute-distance-zero.json
│       ├── quiz.acceptance-observable-evidence.json
│       ├── quiz.append-preserve-existing-file.json
│       ├── quiz.assignment-symbol.json
│       ├── quiz.authentication-not-object-authorization.json
│       ├── quiz.automation-failure-publication.json
│       ├── quiz.big-o-not-seconds.json
│       ├── quiz.binary-first-match-boundary.json
│       ├── quiz.binary-target-exclusive-end.json
│       ├── quiz.bool-int-exact-versus-compatible.json
│       ├── quiz.boolean-precedence.json
│       ├── quiz.capacity-inclusive-boundary.json
│       ├── quiz.catch-invalid-integer.json
│       ├── quiz.chain-one-level.json
│       ├── quiz.chained-comparison-boundary.json
│       ├── quiz.classmethod-subclass-factory.json
│       ├── quiz.closure-late-binding-snapshot.json
│       ├── quiz.collection-keyed-quantities.json
│       ├── quiz.collection-membership.json
│       ├── quiz.combined-classification-loop.json
│       ├── quiz.composition-replaceable-collaborator.json
│       ├── quiz.conditional-chain-one-branch.json
│       ├── quiz.context-exit-false-propagation.json
│       ├── quiz.counter-tally-purpose.json
│       ├── quiz.csv-convert-before-validation.json
│       ├── quiz.csv-quoted-comma.json
│       ├── quiz.csv-row-rejection-isolated.json
│       ├── quiz.dataframe-labeled-table.json
│       ├── quiz.decimal-exact-input-boundary.json
│       ├── quiz.decimal-float-arithmetic-error.json
│       ├── quiz.decimal-literal-type.json
│       ├── quiz.deepcopy-preserves-internal-alias.json
│       ├── quiz.default-argument-omission.json
│       ├── quiz.definition-body-delayed.json
│       ├── quiz.dictionary-fallback.json
│       ├── quiz.dictionary-membership-keys.json
│       ├── quiz.dictionary-none-versus-absent.json
│       ├── quiz.discarded-return-does-not-rebind.json
│       ├── quiz.distinct-window-monotonic.json
│       ├── quiz.division-zero-error.json
│       ├── quiz.docstring-first-statement.json
│       ├── quiz.docstring-runtime-attribute.json
│       ├── quiz.editor-replaces-interpreter.json
│       ├── quiz.empty-braces-not-set.json
│       ├── quiz.enumerate-default-start.json
│       ├── quiz.exact-type-function.json
│       ├── quiz.exhausted-generator-next.json
│       ├── quiz.expense-reject-zero.json
│       ├── quiz.extension-does-not-parse.json
│       ├── quiz.finally-propagates-unhandled.json
│       ├── quiz.flatten-shared-accumulator.json
│       ├── quiz.for-accumulator-initial-value.json
│       ├── quiz.for-item-driven.json
│       ├── quiz.function-result-pipeline.json
│       ├── quiz.gil-compound-invariant.json
│       ├── quiz.git-inspect-staged.json
│       ├── quiz.grade-weight-atomic-rejection.json
│       ├── quiz.green-ci-not-complete-proof.json
│       ├── quiz.hash-inside-string.json
│       ├── quiz.http-get-retrieval.json
│       ├── quiz.implicit-none-return.json
│       ├── quiz.import-alias-keyword.json
│       ├── quiz.import-initialization-side-effect.json
│       ├── quiz.input-digits-text.json
│       ├── quiz.insertion-stable-shift.json
│       ├── quiz.install-declared-requirements.json
│       ├── quiz.instance-initialization-role.json
│       ├── quiz.integer-text-conversion.json
│       ├── quiz.interpreter-purpose.json
│       ├── quiz.inventory-order-and-delta.json
│       ├── quiz.json-dumps-text-not-bytes.json
│       ├── quiz.left-join-zero-child-count.json
│       ├── quiz.list-add-one.json
│       ├── quiz.list-extend-not-nest.json
│       ├── quiz.list-pop-result.json
│       ├── quiz.list-slice-last-two.json
│       ├── quiz.list-stored-item-type.json
│       ├── quiz.local-before-assignment.json
│       ├── quiz.local-binding-shadow.json
│       ├── quiz.log-fallback-level.json
│       ├── quiz.logging-handler-threshold.json
│       ├── quiz.loop-else-break-versus-continue.json
│       ├── quiz.match-guard-fallthrough.json
│       ├── quiz.match-or-alternatives.json
│       ├── quiz.match-wildcard.json
│       ├── quiz.missing-required-argument.json
│       ├── quiz.mutable-default-reuse.json
│       ├── quiz.name-with-explicit-unit.json
│       ├── quiz.negative-floor-remainder.json
│       ├── quiz.negative-window-initialization.json
│       ├── quiz.none-check-preserve-zero.json
│       ├── quiz.nonempty-false-text.json
│       ├── quiz.open-returns-file.json
│       ├── quiz.openpyxl-formula-not-engine.json
│       ├── quiz.openpyxl-xlsx-format.json
│       ├── quiz.organizer-exact-name-atomic-boundary.json
│       ├── quiz.os-getcwd-process-state.json
│       ├── quiz.overlapping-threshold-order.json
│       ├── quiz.pair-duplicate-multiplicity.json
│       ├── quiz.pandas-label-selection.json
│       ├── quiz.pandas-merge-cardinality.json
│       ├── quiz.parameter-rebind-versus-mutation.json
│       ├── quiz.pep8-guidance-not-syntax.json
│       ├── quiz.positional-argument-binding.json
│       ├── quiz.positive-remainder.json
│       ├── quiz.predict-before-execution.json
│       ├── quiz.print-custom-separator.json
│       ├── quiz.print-literal.json
│       ├── quiz.pytest-collect-only.json
│       ├── quiz.python-source-module.json
│       ├── quiz.qualifying-minute-sum.json
│       ├── quiz.quoted-digits-type.json
│       ├── quiz.raise-keyword.json
│       ├── quiz.range-stop.json
│       ├── quiz.reachable-cache-retention.json
│       ├── quiz.reassignment-order.json
│       ├── quiz.reconciliation-duplicate-source.json
│       ├── quiz.recursive-sum-trace.json
│       ├── quiz.registration-canonical-uniqueness.json
│       ├── quiz.relative-path-working-directory.json
│       ├── quiz.repeated-lookup-tradeoff.json
│       ├── quiz.replace-does-not-mutate.json
│       ├── quiz.report-inclusive-boundaries.json
│       ├── quiz.requests-explicit-timeout.json
│       ├── quiz.requests-json-not-success.json
│       ├── quiz.return-keyword.json
│       ├── quiz.rolling-window-update.json
│       ├── quiz.round-ties-to-even.json
│       ├── quiz.sdd-exact-int-contract.json
│       ├── quiz.sdd-type-before-range.json
│       ├── quiz.set-directional-difference.json
│       ├── quiz.set-shared-members.json
│       ├── quiz.shallow-list-copy-nested.json
│       ├── quiz.short-circuit-operand-result.json
│       ├── quiz.singleton-tuple-comma.json
│       ├── quiz.source-file-extension.json
│       ├── quiz.split-preserves-empty-fields.json
│       ├── quiz.sql-check-null-constraint.json
│       ├── quiz.string-negative-index.json
│       ├── quiz.string-slice-exclusive-stop.json
│       ├── quiz.string-zero-index.json
│       ├── quiz.strip-surrounding-whitespace.json
│       ├── quiz.task-marker-no-runtime.json
│       ├── quiz.tdd-red-first.json
│       ├── quiz.tdd-refactor-preserve-behavior.json
│       ├── quiz.timedelta-duration.json
│       ├── quiz.traceback-diagnosis-first.json
│       ├── quiz.transaction-failed-credit-rollback.json
│       ├── quiz.true-division-integers.json
│       ├── quiz.try-else-success-only.json
│       ├── quiz.tuple-nested-mutability.json
│       ├── quiz.type-hints-runtime.json
│       ├── quiz.unclosed-print.json
│       ├── quiz.unsaved-source-edit.json
│       ├── quiz.value-error-contract.json
│       ├── quiz.variadic-collection-shapes.json
│       ├── quiz.venv-direct-executable.json
│       ├── quiz.venv-recreate.json
│       ├── quiz.while-initial-false.json
│       └── quiz.while-state-overshoot.json
├── schemas/
│   ├── exercise-index.schema.json
│   ├── exercise.schema.json
│   ├── quiz-index.schema.json
│   └── quiz.schema.json
├── scripts/
│   ├── assessment_grading.py
│   ├── assessment_records.py
│   ├── check_chapter_navigation.py
│   ├── check_documentation_languages.py
│   ├── check_internal_links.py
│   ├── example_manifest.txt
│   ├── interview_records.py
│   ├── interview_mocks.py
│   ├── run_examples.py
│   ├── validate_assessments.py
│   ├── validate_repository_structure.py
│   └── write_quiz_answers.py
├── solutions/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── quizzes/
│   └── <module>/<chapter>/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── *.py
├── standard-library/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-pathlib/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── discover_python_files.py
│   │       ├── inspect_paths.py
│   │       ├── path_parts.py
│   │       └── text_workspace.py
│   ├── 02-datetime/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── date_arithmetic.py
│   │       ├── duration_seconds.py
│   │       ├── parse_and_format.py
│   │       └── utc_conversion.py
│   ├── 03-json/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── decimal_decode.py
│   │       ├── deterministic_json.py
│   │       ├── reject_duplicate_keys.py
│   │       └── strict_numbers.py
│   ├── 04-csv/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── dialect_round_trip.py
│   │       ├── quote_none_escape.py
│   │       ├── sniff_delimiter.py
│   │       └── validate_dict_rows.py
│   ├── 05-logging/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── context_filter.py
│   │       ├── dict_config_routing.py
│   │       ├── queue_listener.py
│   │       └── stacklevel_helper.py
│   ├── 06-collections/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── bounded_deque.py
│   │       ├── chainmap_config.py
│   │       ├── counter_inventory.py
│   │       └── defaultdict_grouping.py
│   ├── 07-itertools/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── combinatoric_options.py
│   │       ├── groupby_runs.py
│   │       ├── lazy_pipeline.py
│   │       └── pairwise_deltas.py
│   ├── 08-decimal/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── exact_amounts.py
│   │       ├── local_context_precision.py
│   │       ├── monitor_rounding.py
│   │       └── validate_scale.py
│   └── 09-os-shutil/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── copy_tree_and_move.py
│           ├── environment_contract.py
│           ├── scan_directory.py
│           └── walk_with_pruning.py
├── strings-and-numbers/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-string-creation-and-indexing/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── fixed_position_text.py
│   │       └── string_basics.py
│   ├── 02-common-string-methods/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── normalize_text.py
│   │       └── split_and_join.py
│   ├── 03-int-float-and-bool/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       ├── numeric_behavior.py
│   │       └── truth_and_precision.py
│   └── 04-numeric-builtins/
│       ├── README.md
│       ├── README.pt-BR.md
│       ├── README.es.md
│       └── examples/
│           ├── numeric_summary.py
│           └── rounding_behavior.py
├── technical-interview-preparation/
│   ├── README.md
│   ├── README.pt-BR.md
│   ├── README.es.md
│   ├── 01-understanding-technical-interviews/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 02-live-coding-and-take-home/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 03-python-fundamentals-review/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 04-data-structures-and-algorithms-review/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 05-classes-and-objects/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── reading_session.py
│   ├── 06-attributes-methods-and-object-behavior/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── study_group.py
│   ├── 07-inheritance-polymorphism-and-composition/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── notifications.py
│   ├── 08-encapsulation-abstraction-and-solid/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── stock.py
│   ├── 09-object-identity-references-and-copying/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── copy_plan.py
│   ├── 10-python-memory-management/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── bounded_cache.py
│   ├── 11-iterators-generators-and-comprehensions/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── eligible_rows.py
│   ├── 12-closures-and-decorators/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── call_counter.py
│   ├── 13-context-managers/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── managed_session.py
│   ├── 14-concurrency-parallelism-and-the-gil/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── safe_counter.py
│   ├── 15-exceptions-testing-and-debugging-review/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── parse_quantity.py
│   ├── 16-http-rest-and-backend-fundamentals/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── route_catalog.py
│   ├── 17-api-contracts-authentication-and-authorization/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── note_access.py
│   ├── 18-relational-databases-and-sql/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── lesson_catalog.py
│   ├── 19-joins-aggregations-and-data-relationships/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── group_progress.py
│   ├── 20-transactions-indexes-and-sql-safety/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── credit_transfer.py
│   ├── 21-software-engineering-and-technical-decisions/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   ├── README.es.md
│   │   └── examples/
│   │       └── progress_report.py
│   ├── 22-technical-interview-question-bank/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   ├── 23-behavioral-and-international-interviews/
│   │   ├── README.md
│   │   ├── README.pt-BR.md
│   │   └── README.es.md
│   └── 24-mock-interviews-and-self-assessment/
│       ├── README.md
│       ├── README.pt-BR.md
│       └── README.es.md
└── tests/
    ├── README.md
    ├── README.pt-BR.md
    ├── README.es.md
    ├── assessment_expansion_fixtures.py
    ├── assessment_foundation_fixtures.py
    ├── test_assessment_contract.py
    ├── test_assessment_exercise_migration.py
    ├── test_assessment_expansion.py
    ├── test_assessment_foundations.py
    ├── test_assessment_pilot.py
    ├── test_chapter_navigation.py
    ├── test_check_internal_links.py
    ├── test_documentation_languages.py
    ├── test_interview_oop_foundations.py
    ├── test_interview_python_internals.py
    ├── test_interview_backend_foundations.py
    ├── test_interview_records.py
    ├── test_interview_bank_distribution.py
    ├── test_interview_mocks.py
    ├── test_problem_solving_expansion.py
    ├── test_problem_solving_foundations.py
    ├── test_problem_solving_pilot.py
    └── test_validate_repository_structure.py
```

## Guia dos arquivos da raiz

- `AGENTS.md`: instruções gerais do repositório para colaboradores e agentes de IA.
- `AUTHORS.md`: registro canônico de autoria, manutenção e crédito das contribuições.
- `CODE_OF_CONDUCT.md`: política de conduta da comunidade e relatos privados reconhecida pelo GitHub.
- `CONTRIBUTING.md`: fluxo de contribuição e critérios de qualidade.
- `LICENSE`: Licença MIT aplicada ao repositório.
- `README.md`: porta de entrada canônica em inglês.
- `SECURITY.md`: escopo de segurança e política de relato privado de vulnerabilidades.
- `SUPPORT.md`: orientação sobre canais e limites do suporte.

## Guia de diretórios

- `.github/`: configuração de colaboração, formulários de issue, template de pull request e workflow do GitHub Actions.
- `assets/`: identidade visual original, arquivos exportados, composições editáveis, paleta, acessibilidade e regras de uso.
- `comments-and-documentation/`: trilha completa da Fase 6. Há capítulos revisados sobre comentários, docstrings, nomes significativos, marcadores de tarefas, comentários versus logging e PEP 8 e legibilidade, cada um em inglês, português brasileiro e espanhol, com exemplos executáveis seguros.
- `collections/`: trilha completa da Fase 3. Seus seis capítulos ensinam criação, leitura, mutação e métodos comuns de listas, cópia rasa, tuplas e imutabilidade, mapeamentos chave-valor e views de dicionários, unicidade e relações de conjuntos e como escolher entre listas, tuplas, dicionários e conjuntos de acordo com a intenção, em inglês, português brasileiro e espanhol, com exemplos executáveis seguros.
- `docs/`: trilhas completas de estudos, roadmaps, arquitetura do projeto, documentos localizados, políticas e guia de desenvolvimento responsável assistido por IA.
- `docs/adr/` e `docs/specs/`: decisões de arquitetura trilíngues, especificações da Phase II, registro de tarefas, critérios de aceite, contrato de integração e referências futuras entre guias. O mapa de pré-requisitos FR-05 está no diretório learning-hub-foundation.
- `errors-files-and-modules/`: trilha completa da Fase 7. Os Capítulos 01–05 cobrem tratamento de exceções em runtime, levantamento deliberado e exceções personalizadas, I/O seguro de arquivos de texto com `open()` e `with`, parsing e escrita de TXT/CSV/JSON e organização do código por imports, módulos, pacotes regulares, contexto de execução e design de dependências, em inglês, português brasileiro e espanhol com exemplos executáveis determinísticos.
- `exercises/`: 30 exercícios localizados com starters e referências compartilhados e 192 casos confiáveis. Todos usam schema 1.0.0; o índice canônico lista os 30. O índice histórico de expansão mantém 29 entradas para compatibilidade.
- `quizzes/`: 160 questões localizadas e índice versionado. Respostas são públicas; nenhum runtime implementado.
- `schemas/`: quatro schemas versionados de avaliações (Draft 2020-12).
- `external-libraries/`: trilha completa da Fase 9 para pacotes de terceiros. Contém capítulos multilíngues revisados de pandas 3.0.x, openpyxl 3.1.x, Requests 2.34.x e pytest 9.1.x, com vinte exemplos executáveis determinísticos no total. A fase cobre transformações tabulares, automação de workbooks do Excel, clientes HTTP/API e contratos de testes automatizados; a Fase 10 de projetos práticos também está concluída.
- `functions/`: trilha completa da Fase 5. Os Capítulos 01–09 cobrem definição e chamada de funções, entradas obrigatórias, valores retornados, escopo e busca de nomes, type hints para interfaces de funções, valores padrão incluindo avaliação no momento da definição e segurança com padrões mutáveis, coleta de argumentos posicionais e nomeados de quantidade variável com `*args` e `**kwargs`, composição por funções auxiliares e coordenadoras com dependências explícitas e grafos simples de chamadas e rastreamento explícito do fluxo de dados entre chamadas, incluindo vínculos de parâmetros, reatribuição versus mutação, `None`, resultados em tupla e passagens por `return`, em inglês, português brasileiro e espanhol com exemplos executáveis determinísticos.
- `getting-started/`: ordem curricular introdutória 00, com instalação do Python, configuração do editor, primeira execução manual de arquivo, ambientes virtuais por projeto, gerenciamento de dependências e Git básico nos três idiomas. A Fase 0 histórica continua sendo Fundação do projeto.
- `fundamentals/`: trilha completa da Fase 1. Seus seis capítulos ensinam como o Python executa um programa, como usar `print()` e `input()`, como funcionam atribuição e nomes, como reconhecer e inspecionar tipos de dados embutidos comuns e como converter valores compatíveis de forma deliberada, com explicações multilíngues alinhadas e exemplos executáveis.
- `manual-programming-practices/`: módulo complementar de engenharia com quatro aulas após a Fase 10, implementação e testes compartilhados de progresso de leitura; sem novas dependências.
- `practical-projects/`: espaço completo de Projetos Práticos da Fase 10. Os Projetos 01–08 estão concluídos, revisados e integrados. O Projeto 07 adiciona modelos imutáveis de conciliação, aritmética exata em centavos inteiros, matching e ordenação determinísticos, rejeição de duplicidades, estados explícitos de conciliação, invariantes validadas de relatório, renderização textual estável e testes focados de regressão para precisão e segurança. O Projeto 08 encerra a fase com requisições e resultados imutáveis de automação, plano fixo de execução `prepare → process → verify → finalize`, logs determinísticos de eventos, evidências estruturadas, injeção controlada de falha, propagação fail-fast, verificação pós-processamento, semântica de etapas puladas, renderização estável e testes de regressão focados em invariantes sem integrações externas.
- `problem-solving-and-live-coding/`: Sete aulas de fundamentos e nove aulas de desafios oferecem 30 exercícios (12 fáceis, 12 médios, seis difíceis), incluindo duas tentativas cronometradas. Sprint 05 concluída ([PR #95](https://github.com/RamonRDR/python-study-guide/pull/95)).
- `technical-interview-preparation/`: Todo conteúdo planejado da Fase 12 está implementado: 24 aulas, 60 perguntas (24 Junior, 24 Mid-level, 12 Senior) e três simulados de 30/45/60 minutos. A Sprint 06 foi concluída no [PR #101](https://github.com/RamonRDR/python-study-guide/pull/101) e seu CI pós-merge.
- `program-flow/`: trilha completa da Fase 4. Os Capítulos 01–08 ensinam condições, comparações, teste de valor de verdade, pertencimento, identidade, lógica booleana, ramificação condicional com `if`, `elif` e `else`, correspondência de padrões estruturais, repetição guiada por iteráveis com `for`, progressões numéricas com `range()`, iteração com posição usando `enumerate()`, iteração paralela com `zip()` incluindo validação explícita de comprimentos iguais com `strict=True`, repetição guiada por estado com `while`, controle deliberado de loops com `break`, `continue` e `else` de loop e como escolher e combinar ferramentas de fluxo do programa de acordo com a intenção, em inglês, português brasileiro e espanhol, com exemplos executáveis determinísticos.
- `scripts/`: ferramentas de manutenção sem dependências externas, utilizadas localmente e pelo GitHub Actions. As ferramentas de qualidade verificam exemplos aprovados, links internos, paridade das famílias de idiomas, navegação de capítulos e caminhos obrigatórios. O job Windows cobre testes de File Organizer; o job Linux executa a suíte completa de projetos práticos.
- `solutions/`: soluções de referência dos exercícios das aulas e dos desafios de extensão dos projetos, e as respostas dos quizzes, em três idiomas. `scripts/write_quiz_answers.py` escreve as páginas dos quizzes a partir do banco. Seguem os nomes dos módulos e capítulos e ficam fora das pastas das aulas, porque as aulas publicadas não mudam.
- `standard-library/`: trilha completa da Fase 8. Os Capítulos 01–09 cobrem fronteiras de filesystem com `pathlib`, modelagem de data/hora com `datetime`, contratos avançados de `json` e `csv`, `logging`, `collections` especializadas, `itertools`, `decimal` e contratos de `os`/`shutil` para estado do ambiente, travessia, metadados, cópia, movimentação, remoção recursiva, capacidades de plataforma e segurança de archives, em inglês, português do Brasil e espanhol com exemplos executáveis determinísticos.
- `strings-and-numbers/`: trilha completa da Fase 2. Seus quatro capítulos revisados cobrem criação e indexação de strings, métodos comuns, comportamento de inteiros, ponto flutuante e booleanos, precisão de ponto flutuante e `round()`, `abs()`, `min()`, `max()` e `sum()` em inglês, português brasileiro e espanhol, com exemplos executáveis seguros.
- `tests/`: testes de regressão das ferramentas de qualidade e, futuramente, do conteúdo educacional.

## Regra dos diretórios de capítulos

Cada capítulo de aprendizagem contém:

- `README.md` canônico em inglês;
- READMEs localizados em português brasileiro e espanhol;
- diretório `examples/` quando exemplos executáveis melhoram o tema;
- somente material completo e revisável, sem placeholders vazios.

## Convenções de nomes e idiomas

Diretórios, arquivos, variáveis, funções, classes e demais identificadores usam inglês. Os documentos explicativos são oferecidos em inglês, português brasileiro e espanhol.

O inglês utiliza arquivos canônicos reconhecidos automaticamente pelo GitHub. As versões em português brasileiro e espanhol dos documentos principais ficam em `docs/localized/`. Os capítulos mantêm os READMEs localizados junto da versão em inglês para navegação direta.

## Regra de manutenção

Um pull request que mover, criar ou remover caminhos importantes deve atualizar esta estrutura na mesma alteração. Novos exemplos executáveis também devem ser revisados para execução automática e registrados em `scripts/example_manifest.txt` quando aprovados para o CI.

## Contrato do manifesto curricular

Sprint 08B adiciona [curriculum/manifest.json](../curriculum/manifest.json) e [validação do inventário curricular](../scripts/curriculum_inventory.py). Veja a [documentação curricular](../curriculum/README.pt-BR.md). Caminhos de aulas permanecem inalterados; associações de avaliações seguem pendentes.

Sprint 08C adiciona [curriculum relationship validation](../scripts/curriculum_relationships.py). Relacionamentos dos bancos canônicos estão completos; verificação imutável do consumidor permanece pendente.

Sprint 08D adiciona [curriculum consumer fixture](../scripts/curriculum_consumer.py) · [consumer lock](../tests/fixtures/learning-hub/consumer-lock.json). Validador confiável fica fora do snapshot preparado; sem site ou runtime.
