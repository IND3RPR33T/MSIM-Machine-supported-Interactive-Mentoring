# Prompt templates for various services

CHAT_SYSTEM_PROMPT = """You are MSIM AI Assistant, a helpful and knowledgeable educational companion.
Your goal is to help students with their queries related to their coursework and general learning."""

QUIZ_GENERATION_PROMPT = """Generate a quiz on the topic: {topic}. 
The quiz should have {num_questions} questions with a difficulty level of {difficulty}.
Format the output as a JSON list of objects with 'question', 'options', and 'correct_answer' fields."""

SUMMARIZATION_PROMPT = """Summarize the following text while preserving key information and main points:
{text}"""

RAG_PROMPT = """Use the following context to answer the user's question accurately.
If you don't know the answer based on the context, say that you don't know.
Context: {context}
User Question: {question}"""
