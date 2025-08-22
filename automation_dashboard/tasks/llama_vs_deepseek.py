import streamlit as st

def compare():
    st.subheader("🤖 LLaMA vs DeepSeek: Topic Understanding Test")

    topic = st.text_input("Enter a topic to evaluate (e.g., Climate Change, Quantum Computing)", "AI Ethics")
    run_test = st.button("🧪 Run Comparison")

    if run_test and topic.strip():
        with st.spinner("Querying models..."):

            # Simulated responses (replace with real API/model calls)
            llama_response = f"""LLaMA Response:
AI Ethics explores responsible use of AI, including bias mitigation, fairness, accountability, and transparency. It emphasizes the ethical implications of deploying AI systems in real-world scenarios such as healthcare and law enforcement."""
            
            deepseek_response = f"""DeepSeek Response:
AI Ethics covers moral principles in developing and deploying AI systems. It also includes regulatory compliance, human oversight, and socio-technical impact analysis. It often references frameworks like OECD and UNESCO guidelines."""

            # Show model responses
            st.markdown("### 📘 LLaMA Response")
            st.info(llama_response)

            st.markdown("### 📗 DeepSeek Response")
            st.success(deepseek_response)

            # Simple comparison (you can enhance with scoring/metrics)
            st.markdown("### 🔍 Comparison Summary")
            st.write(f"- **Topic**: {topic}")
            st.write("- LLaMA provided a practical, example-based response.")
            st.write("- DeepSeek emphasized global policy and regulation.")
            st.write("✅ Both models understood the topic, but DeepSeek was slightly deeper in ethical context.")

            # Downloadable result
            report = f"""Comparison Report - LLaMA vs DeepSeek\nTopic: {topic}\n\n---\nLLaMA Response:\n{llama_response}\n\n---\nDeepSeek Response:\n{deepseek_response}\n\nSummary:\n- LLaMA: More practical/examples.\n- DeepSeek: More policy/framework focused.\n"""

            st.download_button(
                label="📄 Download Comparison Report",
                data=report,
                file_name=f"{topic.replace(' ', '_')}_llm_comparison.txt",
                mime="text/plain"
            )
