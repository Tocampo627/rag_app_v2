# Professional Profile RAG Application
I am developing a Retrieval-Augmented Generation (RAG) application that enables users to inquire about my professional background, technical skills, education, and experience.

As a software engineer with experience in Java, Spring Boot, and backend development, I am using this project to expand my skills in Python, cloud-based AI services, vector databases, and Applied AI Engineering.

My objective extends beyond developing a functional AI application; I aim to gain a comprehensive understanding of the architectural decisions, engineering principles, and challenges associated with integrating AI into real-world software systems.

Technology Stack
---
* **Python**
* **Amazon Bedrock:** For accessing and invoking AI models.
* **Amazon Titan Text Embeddings V2:** Embedding model
* **ChromaDB:** Vector database for storing embeddings, document chunks, metadata, and performing similarity searches.
* **Boto3:** AWS SDK that enables my Python application to communicate with AWS services.
* **Markdown:** To organize and store the application's knowledge base.

## Application Architecture

This application implements RAG architecture. Here is the proposed flow:
```mermaid
flowchart LR
    subgraph Ingestion
        A[Load documents] --> B[Split into chunks] --> C[Generate embeddings] --> D[(Vector store)]
    end
    subgraph Query
        Q[User question] --> E[Similarity search] --> F[Augment prompt] --> G[Generate response]
    end
    D --> E
```

| Phase | Stage | What it does                                                           | Status   |
|---|---|------------------------------------------------------------------------|----------|
| Ingestion | 1. Document loading | Reads the source documents into the application                        | Complete |
| Ingestion | 2. Document chunking | Splits documents into smaller chunks that can be searched individually | Complete      |
| Ingestion | 3. Embedding generation | Converts each chunk into a vector that represents its meaning          | Complete      |
| Ingestion | 4. Vector storage | Stores the vectors so they can be searched                             | Complete      |
| Retrieval | 5. Similarity-based retrieval | Finds the stored chunks closest in meaning to the question             | WIP      |
| Augmentation | 6. Context augmentation | Adds the retrieved chunks to the prompt                                | WIP      |
| Generation | 7. Response generation | Sends the augmented prompt to a language model to produce an answer    | WIP      |

My Notes on what I am learning:
---
### Keeping RAG data in sync

My first version used sequential IDs (file name plus chunk index). Those IDs can shift when a document changes, and old chunks can be left behind.

I now create each ID from a SHA-256 hash of the source file name and chunk text. On each run, the pipeline compares the IDs from the current documents with those in ChromaDB, embeds only what is missing, and deletes what no longer exists.

One limitation is that chunks are a fixed size, so adding text early in a file can shift the later chunks and cause them to be embedded again. Splitting by Markdown heading could reduce this.
### Significance of Reliable AI Responses

I observed that AI-generated responses may appear confident and persuasive, yet still be incorrect. In a Retrieval-Augmented Generation (RAG) application, this issue arises when the knowledge base contains outdated, incomplete, or inaccurately stored information.

For instance, if a company updates an internal policy but the ingestion pipeline does not update the corresponding records in the vector database, the language model may continue to generate responses based on the outdated policy.

This realization clarified that AI reliability depends not only on the capabilities of the language model but also on the accuracy, consistency, and timeliness of the information it receives.

I recognize that maintaining a reliable data ingestion and synchronization process is essential for developing trustworthy AI applications.