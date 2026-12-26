"""Streamlit and CLI entry points for the Prompt Engineering Playground."""

from contextlib import redirect_stdout
from io import StringIO

import streamlit as st

import contextual
import custom_practice
import dynamic_prompt_templates
import few_shot
import instruction_constraint
import json_prompting
import one_shot
import prompt_chaining
import prompt_evaluation
import prompt_security
import rag_prompting
import reasoning_workflows
import role_based
import task_decomposition
import zero_shot

from llm_client import MODEL_NAME, capture_llm_calls


PROMPT_TECHNIQUES = {
    "Zero-Shot Prompting": zero_shot.run,
    "One-Shot Prompting": one_shot.run,
    "Few-Shot Prompting": few_shot.run,
    "Role-Based Prompting": role_based.run,
    "Contextual Prompting": contextual.run,
    "Instruction-Based Prompting": instruction_constraint.run,
    "Constraint-Based Prompting": instruction_constraint.run_with_constraints,
    "JSON Prompting": json_prompting.run,
    "RAG-Based Prompting": rag_prompting.run,
    "Dynamic Prompt Templates": dynamic_prompt_templates.run,
    "Prompt Security": prompt_security.run,
    "Prompt Evaluation": prompt_evaluation.run,
    "Task Decomposition": task_decomposition.decomposed_approach,
    "Reasoning Workflow": reasoning_workflows.reasoning_prompting,
    "Prompt Chaining": prompt_chaining.run,
}


def display_trace(calls, heading="Prompt & Response History"):
    st.subheader(heading)
    st.caption(f"Model: {MODEL_NAME} · Captured LLM calls: {len(calls)}")

    if not calls:
        st.info("No LLM calls were captured.")
        return

    for index, call in enumerate(calls, start=1):
        with st.expander(
            f"LLM Call {index} · {call['execution_time']:.2f} seconds",
            expanded=True,
        ):
            col1, col2, col3 = st.columns(3)
            col1.metric("Model", call["model"])
            col2.metric("Temperature", call["temperature"])
            col3.metric("Latency", f"{call['execution_time']:.2f}s")

            if call.get("response_format"):
                st.caption(f"Response format: {call['response_format']}")

            for message_index, message in enumerate(call["messages"], start=1):
                role = message.get("role", "unknown").upper()
                st.markdown(f"**{role} PROMPT · Message {message_index}**")
                st.code(message.get("content", ""), language="text")

            st.markdown("**MODEL RESPONSE**")
            response = call.get("response", "")
            if call.get("response_format") == "json":
                try:
                    st.json(__import__("json").loads(response))
                except Exception:
                    st.code(response, language="text")
            else:
                st.markdown(response)


def run_predefined(technique):
    """Render technique-specific inputs and execute its existing function."""
    if technique == "RAG-Based Prompting":
        question = st.text_area(
            "Ask a company policy question",
            value="Can I get a refund after 10 days?",
            key="predefined_rag_question",
        )
        return lambda: rag_prompting.run(question)

    if technique == "Prompt Security":
        question = st.text_area(
            "Ask ABC Electronics support",
            value="Can I return an unused laptop after 5 days?",
            key="predefined_security_question",
        )
        return lambda: prompt_security.run(question)

    if technique == "Dynamic Prompt Templates":
        customer = st.text_input("Customer name", value="Alex", key="dynamic_customer")
        product = st.text_input("Product name", value="Wireless Headphones", key="dynamic_product")
        review = st.text_area(
            "Customer review",
            value="The sound quality is excellent, but delivery was late.",
            key="dynamic_review",
        )
        return lambda: dynamic_prompt_templates.run(customer, product, review)

    return PROMPT_TECHNIQUES[technique]


def run_streamlit():
    st.set_page_config(
        page_title="LLM Prompt Engineering Playground",
        page_icon="🤖",
        layout="wide",
    )

    st.title("🤖 LLM Prompt Engineering Playground")
    st.write(
        "Explore predefined prompting techniques or transform and test your own prompts."
    )

    mode = st.radio(
        "Practice mode",
        ["Predefined Practice", "Custom Practice"],
        horizontal=True,
    )
    st.divider()

    if mode == "Predefined Practice":
        st.subheader("Predefined Prompt Techniques")
        technique = st.selectbox(
            "Select prompt technique",
            list(PROMPT_TECHNIQUES.keys()),
        )
        runner = run_predefined(technique)

        if st.button("Run Prompt", type="primary", key="run_predefined"):
            output = StringIO()
            try:
                with st.spinner(f"Running {technique}..."):
                    with capture_llm_calls() as calls:
                        with redirect_stdout(output):
                            runner()

                st.success("Execution completed.")
                console_output = output.getvalue().strip()
                if console_output:
                    with st.expander("Technique output / application logs", expanded=True):
                        st.text(console_output)

                display_trace(calls)
            except Exception as exc:
                st.error(f"Execution failed: {exc}")
                if output.getvalue().strip():
                    st.code(output.getvalue(), language="text")

    else:
        with capture_llm_calls() as calls:
            custom_practice.run_custom_practice()

        if calls:
            st.divider()
            display_trace(calls, "Complete Transformation & Execution Trace")


def main():
    """Simple terminal menu for users who prefer CLI execution."""
    options = list(PROMPT_TECHNIQUES.items())

    while True:
        print("\\n===== LLM Prompt Engineering Playground =====")
        for number, (name, _) in enumerate(options, start=1):
            print(f"{number}. {name}")
        print("0. Exit")

        choice = input("\\nSelect your technique: ").strip()

        if choice == "0":
            print("Exiting Prompt Engineering Playground...")
            break

        if not choice.isdigit() or not 1 <= int(choice) <= len(options):
            print("Invalid selection. Please try again.")
            continue

        name, function = options[int(choice) - 1]
        try:
            if name == "RAG-Based Prompting":
                function(input("Ask a company policy question: "))
            elif name == "Prompt Security":
                function(input("Ask ABC Electronics support: "))
            elif name == "Dynamic Prompt Templates":
                function(
                    input("Customer name: "),
                    input("Product name: "),
                    input("Customer review: "),
                )
            else:
                function()
        except Exception as exc:
            print(f"Execution failed: {exc}")


if __name__ == "__main__":
    run_streamlit()
