# -*- coding: utf-8 -*-
"""
CCP Exam Trainer — AACE TCM Framework, Chapter 2: The Total Cost Management Process Map
------------------------------------------------------------------------------------------
UI language: English (primary). Spanish appears ONLY as a small, collapsed, secondary hint.
Answer options: English only (Multiple Choice / Sequencing items).
Dynamic filtering by: Subchapter, Question Type, Difficulty.
Run with:  streamlit run ccp_tcm_process_map_app.py
"""

import random
import streamlit as st
import pandas as pd

# ============================================================
# 1. QUESTION BANK
# ============================================================
# qtype one of: "Multiple Choice", "Fill-in-the-Blank", "Numerical", "Sequencing"
# difficulty one of: "Basic", "Intermediate", "Advanced"
# subchapter reflects the TCM Framework section referenced in the source material.

QUESTION_BANK = [

    {"id": 1, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What is the foundational management model that the TCM process is based upon?",
     "question_es": "¿Cuál es el modelo de gestión fundamental en el que se basa el proceso TCM?",
     "options": ["Six Sigma DMAIC", "Plan, Do, Check, Act (PDCA)", "Agile Scrum", "Lean Kanban"],
     "correct_idx": 1,
     "explain": "The TCM Framework explicitly builds its process map on the Plan-Do-Check-Act (PDCA) cycle, applying it recursively at both the strategic asset management and project control levels."},

    {"id": 2, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Fill-in-the-Blank", "difficulty": "Basic",
     "question_en": "The PDCA cycle is also known as the Deming or ______ cycle.",
     "question_es": "El ciclo PDCA también se conoce como el ciclo Deming o ______.",
     "correct_text": "shewhart",
     "explain": "Walter Shewhart originated the cycle and W. Edwards Deming popularized it, so it is commonly referred to as the Deming or Shewhart cycle."},

    {"id": 3, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "What are the two underlying tenets of the PDCA process cycle and process management?",
     "question_es": "¿Cuáles son los dos principios subyacentes del ciclo PDCA y la gestión de procesos?",
     "options": ["You can't manage what you can't measure; whatever you measure tends to improve.",
                 "Planning is everything; execution is automatic.",
                 "Costs always decrease over time; quality is subjective.",
                 "Inputs dictate outputs; mechanisms are irrelevant."],
     "correct_idx": 0,
     "explain": "The two guiding tenets of PDCA-based process management are that you can't manage what you can't measure, and that whatever is measured tends to improve — this is why the 'Check' step is central to the cycle."},

    {"id": 4, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Sequencing", "difficulty": "Intermediate",
     "question_en": "Order the five stages of the Asset Life Cycle as summarized in the text.",
     "question_es": "Ordene las cinco etapas del Ciclo de Vida del Activo resumidas en el texto.",
     "correct_sequence": ["Ideation", "Creation", "Operation", "Modification", "Termination"],
     "explain": "The text summarizes the asset life cycle chronologically: Ideation (conceiving the need), Creation (building the asset), Operation (using it), Modification (upgrading it), and Termination (retiring it)."},

    {"id": 5, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "Which stage of the asset life cycle is generally NOT considered a project endeavor?",
     "question_es": "¿Qué etapa del ciclo de vida del activo generalmente NO se considera un esfuerzo de proyecto?",
     "options": ["Ideation", "Creation", "Operation", "Termination"],
     "correct_idx": 2,
     "explain": "Operation is an ongoing, continuous activity rather than a temporary, unique endeavor, so it does not meet the definition of a project — unlike Ideation, Creation, and Termination, which are typically executed as projects."},

    {"id": 6, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Numerical", "difficulty": "Basic",
     "question_en": "The life cycle of most projects can be summarized in how many sequential phases?",
     "question_es": "El ciclo de vida de la mayoría de los proyectos se puede resumir en ¿cuántas fases secuenciales?",
     "correct_num": 4,
     "explain": "The text summarizes the project life cycle in four sequential phases: Ideation, Planning, Execution, and Closure."},

    {"id": 7, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Sequencing", "difficulty": "Basic",
     "question_en": "Order the four sequential phases of the Project Life Cycle.",
     "question_es": "Ordene las cuatro fases secuenciales del Ciclo de Vida del Proyecto.",
     "correct_sequence": ["Ideation", "Planning", "Execution", "Closure"],
     "explain": "The project life cycle proceeds in the sequence Ideation, Planning, Execution, then Closure — each phase building on the deliverables of the one before it."},

    {"id": 8, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What term refers to project strategies that have highly overlapping phases to achieve faster cycle times?",
     "question_es": "¿Qué término se refiere a estrategias de proyecto con fases muy superpuestas para lograr ciclos más rápidos?",
     "options": ["Recursive engineering", "Fast tracking or concurrent engineering", "Sequential engineering", "Waterfall methodology"],
     "correct_idx": 1,
     "explain": "Fast tracking (concurrent engineering) is defined as deliberately overlapping project phases that would normally run sequentially, in order to compress overall schedule duration."},

    {"id": 9, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Fill-in-the-Blank", "difficulty": "Intermediate",
     "question_en": "In process mapping, the transforming mechanisms that convert inputs to outputs are referred to as tools, techniques, or ______.",
     "question_es": "En el mapeo de procesos, los mecanismos que convierten entradas en salidas se denominan herramientas, técnicas o ______.",
     "correct_text": "sub-processes",
     "explain": "Process mapping conventions describe the mechanisms that transform inputs into outputs as tools, techniques, or sub-processes, since they are the 'how' of the transformation."},

    {"id": 10, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "TCM is considered a 'governing' process. What does a governing process do?",
     "question_es": "TCM se considera un proceso 'gobernante'. ¿Qué hace un proceso gobernante?",
     "options": ["It creates physical assets directly.", "It directs or controls other processes.",
                 "It provides enhanced outputs to external customers.", "It establishes capabilities for external stakeholders."],
     "correct_idx": 1,
     "explain": "A governing process directs or controls the activities of other processes — this is exactly how TCM is characterized relative to strategic asset management and project control."},

    {"id": 11, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "According to the text, what type of process is a project?",
     "question_es": "Según el texto, ¿qué tipo de proceso es un proyecto?",
     "options": ["Governing process", "Asset creating process", "Value adding process", "Enabling process"],
     "correct_idx": 1,
     "explain": "A project is classified as an asset-creating process because its purpose is to produce or modify a physical or intangible asset, distinguishing it from ongoing operational or governing processes."},

    {"id": 12, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Numerical", "difficulty": "Basic",
     "question_en": "The TCM process map has how many primary levels, referred to as strategic asset management and project control?",
     "question_es": "¿Cuántos niveles primarios tiene el mapa del proceso TCM (gestión de activos estratégicos y control de proyectos)?",
     "correct_num": 2,
     "explain": "The TCM process map is structured into two primary levels: Strategic Asset Management (selecting the right investments) and Project Control (executing them well), reflecting the SAM vs. PC hierarchy."},

    {"id": 13, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Fill-in-the-Blank", "difficulty": "Advanced",
     "question_en": "Project control is a recursive process nested within the 'do' step of the ______ ______ management process cycle. (Two words)",
     "question_es": "El control de proyectos es un proceso recursivo anidado dentro del paso 'hacer' del ciclo de gestión de ______ ______.",
     "correct_text": "strategic asset",
     "explain": "Because project control is nested within the 'do' step of the strategic asset management cycle, it operates recursively relative to the broader SAM process — a smaller PDCA loop inside a larger one."},

    {"id": 14, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "What is the main difference in focus between Strategic Asset Management (SAM) and Project Control?",
     "question_es": "¿Cuál es la diferencia principal de enfoque entre SAM y Control de Proyectos?",
     "options": ["SAM focuses on doing projects right; Project Control focuses on doing the right projects.",
                 "SAM focuses on day-to-day project tasks; Project Control focuses on the macro portfolio.",
                 "SAM focuses on doing the right projects; Project Control focuses on doing the projects right.",
                 "There is no difference; they are synonymous."],
     "correct_idx": 2,
     "explain": "SAM is concerned with selecting and prioritizing the right investments ('doing the right projects'); Project Control is concerned with executing an approved project efficiently within its baseline ('doing the projects right')."},

    {"id": 15, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What is the main financial objective of many enterprises that SAM attempts to balance?",
     "question_es": "¿Cuál es el objetivo financiero principal que SAM intenta equilibrar?",
     "options": ["Minimize operating costs at all costs.",
                 "Maximize total long-term economic return or profit from asset investments.",
                 "Maximize short-term quarterly dividends.",
                 "Eliminate all risks associated with assets."],
     "correct_idx": 1,
     "explain": "SAM is described as balancing the enterprise's goal of maximizing total long-term economic return (profitability) from its asset investments, not just short-term or single-project gains."},

    {"id": 16, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Sequencing", "difficulty": "Advanced",
     "question_en": "Order the steps of the Strategic Asset Management Process Cycle.",
     "question_es": "Ordene los pasos del Ciclo del Proceso de Gestión de Activos Estratégicos.",
     "correct_sequence": ["Strategic asset planning", "Project implementation",
                          "Strategic asset performance measurement", "Strategic asset performance assessment"],
     "explain": "The SAM process cycle mirrors PDCA logic: Plan (strategic asset planning) → Do (project implementation) → Check (performance measurement) → Act (performance assessment)."},

    {"id": 17, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "In the SAM process map, which section covers the elicitation of needs and desires from customers and stakeholders?",
     "question_es": "¿Qué sección del mapa SAM cubre la obtención de necesidades de clientes y partes interesadas?",
     "options": ["Section 3.1 Requirements Elicitation and Analysis", "Section 3.2 Asset Planning",
                 "Section 3.3 Investment Decision Making", "Section 4.1 Strategic Asset Implementation"],
     "correct_idx": 0,
     "explain": "Section 3.1, 'Requirements Elicitation and Analysis,' is specifically the SAM step dedicated to capturing stakeholder needs and desires before asset planning begins."},

    {"id": 18, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What process compares the processes and performance of an enterprise's endeavors to the best in their class?",
     "question_es": "¿Qué proceso compara procesos y desempeño con los mejores de su clase?",
     "options": ["Forecasting", "Benchmarking", "Value Engineering", "Change Management"],
     "correct_idx": 1,
     "explain": "Benchmarking is defined as comparing an enterprise's own processes and performance against best-in-class organizations, used within SAM to identify improvement opportunities."},

    {"id": 19, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Fill-in-the-Blank", "difficulty": "Intermediate",
     "question_en": "In terms of asset management, ______ is the end result of a decision when actions are taken to invest resources in an asset investment option.",
     "question_es": "En gestión de activos, la ______ es el resultado final de invertir recursos en una opción de inversión.",
     "correct_text": "resource allocation",
     "explain": "Resource allocation is the term used for the tangible result of an investment decision — it describes what actually happens once resources are committed to a chosen asset option."},

    {"id": 20, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Multiple Choice", "difficulty": "Advanced",
     "question_en": "Which of the following is an input to Strategic Asset Management?",
     "question_es": "¿Cuál de los siguientes es una entrada a la Gestión de Activos Estratégicos?",
     "options": ["Project Implementation Basis", "Managed Asset Portfolio",
                 "External Benchmarking Information", "Asset Historical Data"],
     "correct_idx": 2,
     "explain": "External benchmarking information originates outside the enterprise and feeds into SAM as an input, whereas the other choices (Project Implementation Basis, Managed Asset Portfolio, Asset Historical Data) are typically SAM outputs or internally generated data."},

    {"id": 21, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Sequencing", "difficulty": "Advanced",
     "question_en": "Order the flow of information in the SAM process, starting from the top.",
     "question_es": "Ordene el flujo de información en el proceso SAM, comenzando desde arriba.",
     "correct_sequence": ["Business Strategies, Goals, Objectives", "Requirements Elicitation and Analysis",
                          "Asset Planning", "Investment Decision Making"],
     "explain": "The SAM information flow starts at the top with Business Strategies, Goals, and Objectives, which cascade in order into Requirements Elicitation and Analysis, then Asset Planning, then Investment Decision Making."},

    {"id": 22, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "What is the definition of 'Profitability' in the context of SAM?",
     "question_es": "¿Cuál es la definición de 'Rentabilidad' en el contexto de SAM?",
     "options": ["The total cost of an asset over its life cycle.",
                 "A financial measure of the excess income over expenditure during a period of time.",
                 "The process of comparing costs between projects.",
                 "The initial capital investment required for an asset."],
     "correct_idx": 1,
     "explain": "Profitability is defined financially as the excess of income over expenditure during a period of time, distinguishing it from cost, resource allocation, or capital investment concepts."},

    {"id": 23, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Numerical", "difficulty": "Intermediate",
     "question_en": "'Fast tracking' involves overlapping project phases to achieve faster cycle times. If a standard project has 4 sequential phases, how many phases remain after the first 2 are completed?",
     "question_es": "Si un proyecto estándar tiene 4 fases secuenciales, ¿cuántas fases quedan tras completar las primeras 2?",
     "correct_num": 2,
     "explain": "With 4 sequential phases, completing the first 2 (Ideation, Planning) leaves 2 remaining (Execution, Closure) — fast tracking changes how phases overlap in time, not how many phases exist."},

    {"id": 24, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What is a key characteristic of projects that puts a premium on control and discipline?",
     "question_es": "¿Qué característica clave de los proyectos exige control y disciplina?",
     "options": ["They are ongoing and continuous.",
                 "They are temporary and therefore unique endeavors, inherently uncertain.",
                 "They do not require resource investment.",
                 "They are strictly governed by manufacturing resource planning."],
     "correct_idx": 1,
     "explain": "Because projects are, by definition, temporary and unique undertakings, they carry inherent uncertainty — this is precisely why project control places a premium on discipline and formal control processes."},

    {"id": 25, "subchapter": "2.4 Project Control", "qtype": "Fill-in-the-Blank", "difficulty": "Intermediate",
     "question_en": "A project starts with project scope and execution strategy development, which translates the project ______ basis into controllable project scope definition.",
     "question_es": "El proyecto traduce la base de ______ del proyecto en una definición de alcance controlable.",
     "correct_text": "implementation",
     "explain": "Project scope and execution strategy development is the process that converts the high-level Project Implementation Basis (handed off from SAM) into a controllable, detailed project scope definition."},

    {"id": 26, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "Which process ensures that the scope and plans consider functional importance of scope relative to costs?",
     "question_es": "¿Qué proceso asegura que el alcance considere la importancia funcional respecto al costo?",
     "options": ["Risk Management", "Value Analysis and Engineering", "Cost Accounting", "Procurement Planning"],
     "correct_idx": 1,
     "explain": "Value Analysis and Engineering explicitly evaluates scope elements against their functional importance relative to cost, aiming to eliminate unnecessary cost while preserving required function."},

    {"id": 27, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "Which process ensures that the scope and plans address uncertainty at a point in time in project control?",
     "question_es": "¿Qué proceso asegura que el alcance aborde la incertidumbre en el control de proyectos?",
     "options": ["Value Analysis", "Risk Management", "Schedule Planning", "Resource Planning"],
     "correct_idx": 1,
     "explain": "Risk Management is the discipline that specifically addresses uncertainty at a given point in time by identifying, analyzing, and responding to risks affecting scope and plans."},

    {"id": 28, "subchapter": "2.4 Project Control", "qtype": "Sequencing", "difficulty": "Advanced",
     "question_en": "Order the development of integrated plans in project control.",
     "question_es": "Ordene el desarrollo de planes integrados en el control de proyectos.",
     "correct_sequence": ["Schedule Planning and Development", "Cost Estimating and Budgeting", "Resource Planning"],
     "explain": "Integrated plans are developed in the sequence Schedule Planning and Development → Cost Estimating and Budgeting → Resource Planning, since the schedule establishes the timeline against which costs and resources are subsequently phased."},

    {"id": 29, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "What are the plans developed from the WBS and execution strategy called?",
     "question_es": "¿Cómo se llaman los planes desarrollados a partir de la WBS y la estrategia de ejecución?",
     "options": ["Static models", "Time-phased baselines", "Stochastic estimates", "Deterministic algorithms"],
     "correct_idx": 1,
     "explain": "Plans built from the WBS and execution strategy become time-phased baselines — the reference points against which actual progress and cost will later be measured during execution."},

    {"id": 30, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "Project control is roughly analogous to which processes, with the difference being the focus on projects rather than ongoing operations?",
     "question_es": "El control de proyectos es análogo a qué procesos, enfocados en proyectos y no en operaciones continuas.",
     "options": ["MRP/ERP", "CRM/SAP", "ISO 9000", "Six Sigma"],
     "correct_idx": 0,
     "explain": "Project control is described as analogous to MRP/ERP systems because both plan, monitor, and control resources/activities against a baseline; the key difference is that project control applies this logic to a temporary, unique project rather than ongoing repetitive operations."},

    {"id": 31, "subchapter": "2.4 Project Control", "qtype": "Fill-in-the-Blank", "difficulty": "Basic",
     "question_en": "In project control, ______ is a process to develop a cost plan by allocating estimated costs or prices to controllable cost accounts or activities and time phasing the cost.",
     "question_es": "En control de proyectos, el ______ asigna costos estimados a cuentas de costo controlables y los fasea en el tiempo.",
     "correct_text": "budgeting",
     "explain": "Budgeting is specifically defined as the process of allocating estimated costs to controllable cost accounts or activities and time-phasing them, producing the project's cost baseline."},

    {"id": 32, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What is the definition of a 'Baseline' in project control?",
     "question_es": "¿Cuál es la definición de 'Línea Base' en el control de proyectos?",
     "options": ["A predictive process of estimating duration.", "A plan or target against which performance is measured.",
                 "The process of measuring and reporting actual costs.", "A temporary endeavor to create an asset."],
     "correct_idx": 1,
     "explain": "A baseline is, by definition, the approved plan or target (scope, schedule, or cost) against which actual performance is subsequently measured."},

    {"id": 33, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "Which process measures and reports actual costs for financial reporting and project control purposes?",
     "question_es": "¿Qué proceso mide e informa costos reales con fines de reporte financiero y control?",
     "options": ["Cost Accounting", "Estimating", "Budgeting", "Resource Planning"],
     "correct_idx": 0,
     "explain": "Cost accounting is the process responsible for measuring and reporting actual costs incurred, supporting both financial reporting and project control comparisons against the baseline."},

    {"id": 34, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Numerical", "difficulty": "Advanced",
     "question_en": "The PDCA cycle has 4 steps. If an enterprise performs 5 iterations of the PDCA cycle during a project phase, how many total steps will have been executed?",
     "question_es": "Si se realizan 5 iteraciones del ciclo PDCA (4 pasos c/u), ¿cuántos pasos totales se ejecutan?",
     "correct_num": 20,
     "explain": "Each PDCA iteration comprises 4 steps; 5 iterations therefore total 5 x 4 = 20 steps executed in the project phase."},

    {"id": 35, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What is the output of the planning and scheduling process that documents planned activities and their start and finish times?",
     "question_es": "¿Cuál es la salida del proceso de planificación que documenta actividades y sus fechas?",
     "options": ["A baseline", "A schedule", "A budget", "A WBS"],
     "correct_idx": 1,
     "explain": "A schedule is the specific output of the planning and scheduling process, documenting planned activities along with their start and finish times."},

    {"id": 36, "subchapter": "2.4 Project Control", "qtype": "Fill-in-the-Blank", "difficulty": "Intermediate",
     "question_en": "Value Analysis and Engineering defines value as the ratio of ______ to cost.",
     "question_es": "El Análisis de Valor e Ingeniería define el valor como la razón de ______ a costo.",
     "correct_text": "importance",
     "explain": "Value Analysis and Engineering defines value as the ratio of Function (or importance) to Cost — maximizing this ratio is the core objective of the technique."},

    {"id": 37, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "What is the primary input to Project Control from Strategic Asset Management?",
     "question_es": "¿Cuál es la principal entrada al Control de Proyectos desde SAM?",
     "options": ["Asset Historical Data", "Project Implementation Basis", "External Benchmarking", "Business Strategies"],
     "correct_idx": 1,
     "explain": "The Project Implementation Basis is the key deliverable SAM hands off to Project Control once an investment decision has been made, making it the primary input connecting the two process levels."},

    {"id": 38, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "Which of the following is an output from Project Control?",
     "question_es": "¿Cuál de los siguientes es una salida del Control de Proyectos?",
     "options": ["Project Implementation Basis", "Project Performance Information",
                 "External Benchmarking Information", "Business Strategies"],
     "correct_idx": 1,
     "explain": "Project Performance Information is the feedback Project Control generates and reports upward, describing how the project is actually performing against its baseline."},

    {"id": 39, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What is the definition of 'Scope' in project control?",
     "question_es": "¿Cuál es la definición de 'Alcance' en el control de proyectos?",
     "options": ["A predictive process of estimating duration.",
                 "The sum or end result of all resources and activities to be invested in an asset or project.",
                 "A process to predict the cost of scope.", "A plan or target against which performance is measured."],
     "correct_idx": 1,
     "explain": "Scope is defined as the sum or end result of all resources and activities to be invested in an asset or project — essentially everything that must be delivered."},

    {"id": 40, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Sequencing", "difficulty": "Intermediate",
     "question_en": "Order the recursive steps of a project phase (e.g., the Ideation phase) according to the text.",
     "question_es": "Ordene los pasos recursivos de una fase del proyecto (p.ej., Ideación).",
     "correct_sequence": ["Planning for the phase", "Executing the phase process", "Closure of the phase"],
     "explain": "Each project phase functions as its own recursive PDCA-style cycle: it begins with Planning for the phase, proceeds to Executing the phase process, and ends with Closure of the phase."},

    {"id": 41, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "What does a double-headed arrow indicate in a TCM process map diagram?",
     "question_es": "¿Qué indica una flecha de doble punta en un diagrama de mapa de proceso TCM?",
     "options": ["A one-way flow of physical objects.", "A two-way flow or feedback.",
                 "An alternative tool or technique.", "A skipped process step."],
     "correct_idx": 1,
     "explain": "A double-headed arrow denotes a two-way flow or feedback loop between process elements, as opposed to a single-headed arrow, which shows a strictly one-directional flow."},

    {"id": 42, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Fill-in-the-Blank", "difficulty": "Intermediate",
     "question_en": "Groups of blocks surrounded by a dashed outline in a process map indicate alternative tools, techniques, or sub-processes, or those performed in ______ with each other.",
     "question_es": "Bloques con contorno discontinuo indican herramientas alternativas realizadas en ______ entre sí.",
     "correct_text": "conjunction",
     "explain": "Dashed-outline groupings identify alternative tools, techniques, or sub-processes that are performed in conjunction with (i.e., together with) one another within that process step."},

    {"id": 43, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "Because TCM processes are governing or directing processes, what do the arrows in the process maps represent?",
     "question_es": "¿Qué representan las flechas en los mapas de proceso TCM?",
     "options": ["The flow of physical objects.", "The input and output flow of information or information products.",
                 "The hierarchy of personnel.", "The financial budget constraints."],
     "correct_idx": 1,
     "explain": "Because TCM processes are governing/directing (not asset-creating) processes, the arrows in their process maps represent the flow of information or information products, not physical materials."},

    {"id": 44, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Advanced",
     "question_en": "What is the definition of a 'Recursive Process' as described in Section 2.1.7.5?",
     "question_es": "¿Cuál es la definición de un 'Proceso Recursivo' según la Sección 2.1.7.5?",
     "options": ["A process that moves strictly in a straight line.",
                 "A process model that repeats itself when one of the steps is described at a lower level of detail.",
                 "A process that terminates without producing an output.",
                 "A process that only occurs during the operation phase."],
     "correct_idx": 1,
     "explain": "A recursive process is one whose model repeats itself when any of its steps is expanded to a lower level of detail — this self-similar, nested structure is what makes the TCM process map recursive across strategic and project levels."},

    {"id": 45, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "Which of the following is an enabling process according to the text?",
     "question_es": "¿Cuál de los siguientes es un proceso habilitador según el texto?",
     "options": ["A project", "Total Cost Management", "A process that establishes or provides capabilities for other processes",
                 "A process that provides enhanced outputs to external customers"],
     "correct_idx": 2,
     "explain": "An enabling process is one that establishes or provides capabilities used by other processes (e.g., systems, training, standards), distinguishing it from governing, asset-creating, or value-adding processes."},

    {"id": 46, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Fill-in-the-Blank", "difficulty": "Basic",
     "question_en": "The TCM process map shows how the PDCA model is applied recursively in a ______ manner.",
     "question_es": "El mapa TCM muestra cómo el PDCA se aplica recursivamente de manera ______.",
     "correct_text": "nested",
     "explain": "The TCM process map applies PDCA in a nested manner: the SAM-level PDCA cycle contains the Project Control PDCA cycle within its 'Do' step, which itself contains phase-level PDCA cycles."},

    {"id": 47, "subchapter": "2.1 Process Map Fundamentals", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "In the context of TCM, what are 'Costs'?",
     "question_es": "En el contexto de TCM, ¿qué son los 'Costos'?",
     "options": ["Only monetary investments.", "Any investment of resources in the enterprise's strategic assets.",
                 "Only time investments.", "Only physical resource investments."],
     "correct_idx": 1,
     "explain": "In TCM, 'Costs' are broadly defined as any investment of resources — not just money, but also time, labor, and materials — committed to the enterprise's strategic assets."},

    {"id": 48, "subchapter": "2.3 Strategic Asset Management (SAM)", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "Which section of the TCM Framework further defines the Strategic Asset Management process map and its specific steps?",
     "question_es": "¿Qué sección del Marco TCM define el mapa del proceso SAM y sus pasos?",
     "options": ["Section 2.1", "Section 2.2", "Section 2.3", "Section 2.4"],
     "correct_idx": 2,
     "explain": "Section 2.3 of the TCM Framework is specifically dedicated to further defining the Strategic Asset Management process map and its steps, as distinguished from Section 2.4 (Project Control)."},

    {"id": 49, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Basic",
     "question_en": "Which section of the TCM Framework further defines the Project Control process map and its specific steps?",
     "question_es": "¿Qué sección del Marco TCM define el mapa del proceso de Control de Proyectos y sus pasos?",
     "options": ["Section 2.1", "Section 2.2", "Section 2.3", "Section 2.4"],
     "correct_idx": 3,
     "explain": "Section 2.4 of the TCM Framework is specifically dedicated to further defining the Project Control process map and its steps."},

    {"id": 50, "subchapter": "2.4 Project Control", "qtype": "Multiple Choice", "difficulty": "Intermediate",
     "question_en": "What is the final step of the project control process cycle before it repeats or ends?",
     "question_es": "¿Cuál es el paso final del ciclo de control de proyectos antes de repetirse o terminar?",
     "options": ["Project planning", "Project activity implementation",
                 "Project performance measurement", "Project performance assessment"],
     "correct_idx": 3,
     "explain": "Project performance assessment is the final ('Act') step of the project control cycle — it evaluates measured performance and determines corrective actions before the cycle repeats or the project closes."},
]

SUBCHAPTERS = sorted(set(q["subchapter"] for q in QUESTION_BANK))
QTYPES = ["Multiple Choice", "Fill-in-the-Blank", "Numerical", "Sequencing"]
DIFFICULTIES = ["Basic", "Intermediate", "Advanced"]

# ============================================================
# 2. STREAMLIT APP CONFIG
# ============================================================
st.set_page_config(page_title="CCP Exam Trainer — TCM Process Map", page_icon="🗺️", layout="centered")

st.markdown("""
<style>
.small-es { color:#9aa0a6; font-size:0.74rem; font-style:italic; }
.badge { display:inline-block; padding:2px 10px; border-radius:12px; font-size:0.72rem;
         font-weight:600; margin-right:6px; }
.badge-chapter{ background:#e8f0fe; color:#1a56db;}
.badge-type{ background:#fef3e8; color:#c2650a;}
.badge-diff{ background:#eafbea; color:#1a7f37;}
.qcard { padding:1rem 1.2rem; border:1px solid #e5e7eb; border-radius:10px; margin-bottom:0.8rem; background:#fff;}
</style>
""", unsafe_allow_html=True)

# ============================================================
# 3. SESSION STATE
# ============================================================
def init_state():
    defaults = {
        "quiz_started": False,
        "questions": [],
        "current_idx": 0,
        "answers": {},       # qid -> normalized answer
        "submitted": {},     # qid -> bool (checked/saved)
        "show_summary": False,
        "exam_mode": "Study mode (instant feedback)",
        "seq_display": {},   # qid -> shuffled display order (list of strings) for Sequencing questions
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

def reset_quiz():
    st.session_state.quiz_started = False
    st.session_state.questions = []
    st.session_state.current_idx = 0
    st.session_state.answers = {}
    st.session_state.submitted = {}
    st.session_state.show_summary = False
    st.session_state.seq_display = {}

def is_correct(q, user_answer):
    if user_answer is None:
        return False
    if q["qtype"] == "Multiple Choice":
        return user_answer == q["options"][q["correct_idx"]]
    if q["qtype"] == "Fill-in-the-Blank":
        return str(user_answer).strip().lower() == q["correct_text"].strip().lower()
    if q["qtype"] == "Numerical":
        try:
            return int(user_answer) == int(q["correct_num"])
        except (TypeError, ValueError):
            return False
    if q["qtype"] == "Sequencing":
        return list(user_answer) == list(q["correct_sequence"])
    return False

# ============================================================
# 4. SIDEBAR — DYNAMIC STUDY FILTERS
# ============================================================
st.sidebar.title("🗺️ CCP — TCM Process Map")
st.sidebar.caption("AACE TCM Framework · Chapter 2")
st.sidebar.markdown("---")

st.sidebar.subheader("Study Filters")
st.sidebar.markdown('<span class="small-es">Filtros de estudio</span>', unsafe_allow_html=True)

sel_subchapters = st.sidebar.multiselect(
    "Subchapter", options=SUBCHAPTERS, default=SUBCHAPTERS,
    help="Filter by TCM Framework subchapter (2.1, 2.3, 2.4)."
)
sel_types = st.sidebar.multiselect(
    "Question type", options=QTYPES, default=QTYPES,
    help="Multiple Choice, Fill-in-the-Blank, Numerical, or Sequencing."
)
sel_diff = st.sidebar.multiselect(
    "Difficulty", options=DIFFICULTIES, default=DIFFICULTIES,
    help="Basic / Intermediate / Advanced."
)

num_available = len([
    q for q in QUESTION_BANK
    if q["subchapter"] in sel_subchapters and q["qtype"] in sel_types and q["difficulty"] in sel_diff
])
max_q = max(num_available, 1)
num_questions = st.sidebar.slider(
    "Number of questions", min_value=1, max_value=max_q, value=min(15, max_q)
)

shuffle_q = st.sidebar.checkbox("Shuffle question order", value=True)
shuffle_mc = st.sidebar.checkbox("Shuffle Multiple Choice options", value=True)
exam_mode = st.sidebar.radio(
    "Mode", options=["Study mode (instant feedback)", "Exam mode (grade at end)"], index=0
)

st.sidebar.markdown("---")
st.sidebar.caption(f"Questions available with current filters: **{num_available}**")

colA, colB = st.sidebar.columns(2)
start_clicked = colA.button("▶ Start", use_container_width=True, type="primary")
reset_clicked = colB.button("↺ Reset", use_container_width=True)

if reset_clicked:
    reset_quiz()
    st.rerun()

if start_clicked:
    pool = [
        q for q in QUESTION_BANK
        if q["subchapter"] in sel_subchapters and q["qtype"] in sel_types and q["difficulty"] in sel_diff
    ]
    if not pool:
        st.sidebar.error("No questions match these filters.")
    else:
        if shuffle_q:
            random.shuffle(pool)
        pool = pool[:num_questions]

        session_questions = []
        seq_display = {}
        for q in pool:
            qq = dict(q)
            if qq["qtype"] == "Multiple Choice" and shuffle_mc:
                opts = list(qq["options"])
                correct_text = opts[qq["correct_idx"]]
                random.shuffle(opts)
                qq["options"] = opts
                qq["correct_idx"] = opts.index(correct_text)
            if qq["qtype"] == "Sequencing":
                shuffled = list(qq["correct_sequence"])
                random.shuffle(shuffled)
                seq_display[qq["id"]] = shuffled
            session_questions.append(qq)

        st.session_state.questions = session_questions
        st.session_state.seq_display = seq_display
        st.session_state.current_idx = 0
        st.session_state.answers = {}
        st.session_state.submitted = {}
        st.session_state.show_summary = False
        st.session_state.quiz_started = True
        st.session_state.exam_mode = exam_mode
        st.rerun()

# ============================================================
# 5. MAIN AREA
# ============================================================
st.title("🗺️ CCP Exam Trainer")
st.markdown("###### AACE TCM Framework — Chapter 2: The Total Cost Management Process Map")
st.markdown('<span class="small-es">Entrenador de examen CCP — Capítulo 2, Mapa del Proceso TCM</span>',
            unsafe_allow_html=True)

if not st.session_state.quiz_started:
    st.info(
        "👈 Configure your session in the sidebar (subchapter, question type, difficulty, "
        "number of questions) and click **Start**."
    )
    df = pd.DataFrame(QUESTION_BANK)
    overview = df.groupby(["subchapter", "qtype"]).size().unstack(fill_value=0)
    st.subheader("Question bank overview")
    st.dataframe(overview, use_container_width=True)
    st.caption(f"Total questions in bank: {len(QUESTION_BANK)}")

else:
    questions = st.session_state.questions
    total = len(questions)
    idx = st.session_state.current_idx

    if st.session_state.show_summary or idx >= total:
        # ---------------- SUMMARY VIEW ----------------
        st.subheader("📊 Session Summary")
        correct_count = sum(1 for q in questions if is_correct(q, st.session_state.answers.get(q["id"])))
        pct = round(100 * correct_count / total, 1) if total else 0
        st.metric("Score", f"{correct_count} / {total}", f"{pct}%")

        rows = []
        for q in questions:
            got = st.session_state.answers.get(q["id"])
            rows.append({
                "Subchapter": q["subchapter"],
                "Type": q["qtype"],
                "Difficulty": q["difficulty"],
                "Correct?": "✅" if is_correct(q, got) else "❌",
            })
        df_res = pd.DataFrame(rows)

        st.subheader("Breakdown by subchapter")
        st.dataframe(
            df_res.groupby(["Subchapter"])["Correct?"].apply(lambda s: (s == "✅").sum()).to_frame("Correct")
            .join(df_res.groupby(["Subchapter"]).size().to_frame("Total")),
            use_container_width=True
        )

        st.subheader("Breakdown by question type")
        st.dataframe(
            df_res.groupby(["Type"])["Correct?"].apply(lambda s: (s == "✅").sum()).to_frame("Correct")
            .join(df_res.groupby(["Type"]).size().to_frame("Total")),
            use_container_width=True
        )

        with st.expander("Review all questions & correct answers"):
            for i, q in enumerate(questions, start=1):
                got = st.session_state.answers.get(q["id"])
                ok = is_correct(q, got)
                st.markdown(f"**{i}. [{q['subchapter']}] ({q['qtype']}, {q['difficulty']})**")
                st.write(q["question_en"])
                st.markdown(f'<span class="small-es">{q["question_es"]}</span>', unsafe_allow_html=True)

                if q["qtype"] == "Multiple Choice":
                    correct_text = q["options"][q["correct_idx"]]
                    st.write(f"Your answer: {got if got else '—'}")
                    st.write(f"Correct answer: {correct_text}")
                elif q["qtype"] == "Fill-in-the-Blank":
                    st.write(f"Your answer: {got if got else '—'}")
                    st.write(f"Correct answer: {q['correct_text']}")
                elif q["qtype"] == "Numerical":
                    st.write(f"Your answer: {got if got is not None else '—'}")
                    st.write(f"Correct answer: {q['correct_num']}")
                elif q["qtype"] == "Sequencing":
                    st.write(f"Your order: {' → '.join(got) if got else '—'}")
                    st.write(f"Correct order: {' → '.join(q['correct_sequence'])}")

                st.caption("✅ Correct" if ok else "❌ Incorrect")
                st.info(f"**Why:** {q['explain']}")
                st.markdown("---")

        if st.button("🔁 New session", type="primary"):
            reset_quiz()
            st.rerun()

    else:
        # ---------------- QUESTION VIEW ----------------
        q = questions[idx]
        st.progress(idx / total, text=f"Question {idx + 1} of {total}")

        st.markdown(f"""
        <div class="qcard">
          <span class="badge badge-chapter">{q['subchapter']}</span>
          <span class="badge badge-type">{q['qtype']}</span>
          <span class="badge badge-diff">{q['difficulty']}</span>
          <h4 style="margin-top:0.6rem;">{q['question_en']}</h4>
        </div>
        """, unsafe_allow_html=True)

        with st.expander("🇪🇸 (secondary hint)", expanded=False):
            st.markdown(f'<span class="small-es">{q["question_es"]}</span>', unsafe_allow_html=True)

        already_answered = q["id"] in st.session_state.submitted
        study_mode = st.session_state.exam_mode.startswith("Study")
        disabled_widget = already_answered and study_mode

        user_answer = None

        if q["qtype"] == "Multiple Choice":
            prev = st.session_state.answers.get(q["id"])
            default_idx = q["options"].index(prev) if prev in q["options"] else None
            user_answer = st.radio(
                "Select your answer:", options=q["options"], index=default_idx,
                key=f"mc_{q['id']}", disabled=disabled_widget
            )

        elif q["qtype"] == "Fill-in-the-Blank":
            prev = st.session_state.answers.get(q["id"], "")
            user_answer = st.text_input(
                "Type your answer:", value=prev, key=f"fill_{q['id']}", disabled=disabled_widget
            )

        elif q["qtype"] == "Numerical":
            prev = st.session_state.answers.get(q["id"])
            user_answer = st.number_input(
                "Enter numeric value:", step=1, format="%d",
                value=int(prev) if prev is not None else 0,
                key=f"num_{q['id']}", disabled=disabled_widget
            )

        elif q["qtype"] == "Sequencing":
            display_items = st.session_state.seq_display.get(q["id"], q["correct_sequence"])
            st.write("Select the correct order (1st to last):")
            prev = st.session_state.answers.get(q["id"], [])
            selected = []
            for j in range(len(display_items)):
                available = [it for it in display_items if it not in selected]
                default_pos = prev[j] if prev and j < len(prev) and prev[j] in available else None
                default_index = available.index(default_pos) if default_pos else None
                choice = st.selectbox(
                    f"Position {j + 1}", options=available, index=default_index,
                    key=f"seq_{q['id']}_{j}", disabled=disabled_widget
                )
                if choice:
                    selected.append(choice)
            user_answer = selected

        col1, col2, col3 = st.columns([1, 1, 1])

        if study_mode:
            if not already_answered:
                if col1.button("✅ Check answer", use_container_width=True):
                    st.session_state.answers[q["id"]] = user_answer
                    st.session_state.submitted[q["id"]] = True
                    st.rerun()
            else:
                got = st.session_state.answers.get(q["id"])
                ok = is_correct(q, got)
                if ok:
                    st.success("Correct! ✅")
                else:
                    if q["qtype"] == "Multiple Choice":
                        st.error(f"Incorrect ❌ — Correct answer: {q['options'][q['correct_idx']]}")
                    elif q["qtype"] == "Fill-in-the-Blank":
                        st.error(f"Incorrect ❌ — Correct answer: {q['correct_text']}")
                    elif q["qtype"] == "Numerical":
                        st.error(f"Incorrect ❌ — Correct answer: {q['correct_num']}")
                    elif q["qtype"] == "Sequencing":
                        st.error(f"Incorrect ❌ — Correct order: {' → '.join(q['correct_sequence'])}")
                st.info(f"**Why this is correct:** {q['explain']}")

            nav_label = "Next ➡" if idx < total - 1 else "Finish 🏁"
            if col2.button(nav_label, use_container_width=True, disabled=not already_answered):
                st.session_state.current_idx += 1
                if st.session_state.current_idx >= total:
                    st.session_state.show_summary = True
                st.rerun()

        else:
            # Exam mode — no immediate feedback
            if col1.button("💾 Save answer", use_container_width=True):
                st.session_state.answers[q["id"]] = user_answer
                st.session_state.submitted[q["id"]] = True

            nav_label = "Next ➡" if idx < total - 1 else "Finish 🏁"
            if col2.button(nav_label, use_container_width=True):
                if user_answer not in (None, ""):
                    st.session_state.answers[q["id"]] = user_answer
                st.session_state.current_idx += 1
                if st.session_state.current_idx >= total:
                    st.session_state.show_summary = True
                st.rerun()

        if idx > 0:
            if col3.button("⬅ Previous", use_container_width=True):
                st.session_state.current_idx -= 1
                st.rerun()

        st.caption(f"Answered so far: {len(st.session_state.answers)} / {total}")
