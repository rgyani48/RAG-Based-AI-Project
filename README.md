# RAG-Based Python Course Assistant

This project is a **Retrieval-Augmented Generation (RAG)** assistant for a Python course.  
It allows you to ask questions about course videos and get human-like answers using embeddings + LLM.

## Features

- Processes audio/video subtitles into chunks and embeddings
- Uses LLM to answer questions
- Provides video number, title, and timestamps
- Only answers questions related to the course

## Folder Structure

- `audios/` → Audio files of course lectures (ignored in GitHub)  
- `videos/` → Original course videos (ignored)  
- `jsons` → Preprocessed subtitle chunks from audio (ignored)  
- `mp3_to_json.py` → Scripts for processing audio to JSON:
    - `mp3_to_json.py` → Converts mp3 audio to JSON chunks
    - `preprocess_json.py` → Cleans and formats JSON chunks
    - `merge_chunks.py` → Merges multiple JSON chunks
- `embeddings.joblib` → Saved embeddings for retrieval  
- `process_incoming.py` → Main RAG script for answering questions  
- `.gitignore` → Specifies files/folders Git should ignore  



