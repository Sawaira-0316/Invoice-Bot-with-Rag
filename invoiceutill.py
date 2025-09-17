from langchain_core.prompts import PromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings

# define pages and embeddings
loader = PyPDFLoader("sample_invoice.pdf")
 # <-- replace with your PDF path
 # <-- replace with your PDF path
pages = loader.load_and_split()

embeddings = OpenAIEmbeddings()

vector = FAISS.from_documents(pages, embeddings)

template = """
Extract the following fields from the document content below and return **JSON ONLY** with exactly these keys:

- university_name
- student_name
- roll_no
- session
- department
- subject
- instructor            # e.g., 'Submitted by', 'Supervisor', or 'Instructor'
- topics                 # array of major topic headings (e.g., Star/Ring/Bus/Mesh/Tree/Hybrid Topology)
- subtopics              # array of notable subheadings or bullet themes (CPU, GPU, OS role, Windows vs Ubuntu points)

Rules:
- Values may be jumbled due to PDF extraction; infer and normalize labels (e.g., "Name:" -> student_name).
- Trim extraneous punctuation/spaces; keep text, no markdown.
- If a field is missing, use an empty string "" (or [] for lists).
- Do not include any additional keys, commentary, or code fences.
- For topics/subtopics, return concise strings (no more than ~12 words each).

Expected JSON shape:
{
  "university_name": "The Islamia University Bahawalpur",
  "student_name": "Abdul Rahman",
  "roll_no": "F22BDOCS1M08095",
  "session": "BS, ADP CS 8th (2M)",
  "department": "Computer Science",
  "subject": "Parallel Distributed",
  "instructor": "Dr. Nadia Rasheed",
  "topics": ["Star Topology", "Ring Topology", "Bus Topology", "Mesh Topology", "Tree Topology", "Hybrid Topology"],
  "subtopics": ["CPU in Parallel Processing", "GPU in Parallel Processing", "Role of the OS", "Windows vs Ubuntu differences"]
}

<context>
{context}
</context>
"""

prompt = PromptTemplate.from_template(template)

llm = ChatOpenAI(temperature=0, model="gpt-3.5")

retriever = vector.as_retriever()

document_chain = create_stuff_documents_chain(llm, prompt)

retrieval_chain = create_retrieval_chain(retriever, document_chain)

answer_content = retrieval_chain.invoke({"input": ""})["answer"]

print("Extracted Data:")
print(answer_content)
