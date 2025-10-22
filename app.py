# app.py
import streamlit as st
import pandas as pd

# Page setup
st.set_page_config(page_title="Word Sorter", page_icon="📝", layout="centered")

# Title and signature
st.title("Word Sorter by Letter Count")
st.markdown('<For team TW</small>', unsafe_allow_html=True)

# Instructions
st.markdown(
    "Enter your words below, **one word per line**. "
    "The app will remove duplicates, count letters (ignoring spaces), and display a sorted table."
)

# Multi-line text area input
user_input = st.text_area("Enter words (one per line):", height=200)

if st.button("Sort Words"):
    if not user_input.strip():
        st.warning("Please enter at least one word.")
    else:
        # Split input into lines and clean
        words = [line.strip() for line in user_input.splitlines() if line.strip()]

        # Remove duplicates (case-insensitive, keep first occurrence)
        unique_words = list(dict.fromkeys(word.upper() for word in words))

        # Prepare (letter_count, cleaned_word) pairs
        data = []
        for word in unique_words:
            cleaned_word = word.replace(" ", "")  # ignore spaces for counting
            letter_count = len(cleaned_word)
            data.append((letter_count, cleaned_word))

        # Sort by letter count
        data.sort(key=lambda x: x[0])

        # Group words by letter count
        grouped = {}
        for count, word in data:
            grouped.setdefault(count, []).append(word)

        # Build table data
        table_data = []
        for count, words_list in grouped.items():
            table_data.append({
                "Letter Count": f"{count} Letters",
                "Potential Answer(s)": ", ".join(words_list)
            })

        # Build DataFrame
        df = pd.DataFrame(table_data)

        # --- Copy-friendly Markdown table ---
        st.markdown("### Sorted Words Table (Copy-friendly)")

        # Build Markdown manually to avoid tabulate dependency
        markdown_table = "| Letter Count | Potential Answer(s) |\n"
        markdown_table += "|--------------|-------------------|\n"
        for _, row in df.iterrows():
            markdown_table += f"| {row['Letter Count']} | {row['Potential Answer(s)']} |\n"

        st.markdown(markdown_table)
