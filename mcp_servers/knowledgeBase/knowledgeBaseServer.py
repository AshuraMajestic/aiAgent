
from fastmcp import FastMCP

from rag import search
import logging

logger = logging.getLogger(__name__)
knowledgeBaseServer = FastMCP("Knowledge Base Server")

@knowledgeBaseServer.tool()
def search_knowledge_base(query):
    """ Searches the NIMBUS DYNAMICS PVT. LTD. company knowledge base: leave, medical, HR, rc, tech, travel expense, and other company policies. Returns the most relevant passages to the query with their source. Use it for any question related to company policies, procedures, and guidelines."""
    results=search(query)
    logger.info(f"search_knowledge_base({query})")
    for  r in results:
        logger.info(f"  ->{r['source']}: {r['text']} #{r['chunk_id']}")
    blocks=[]
    for r in results:
        sourceFileName=r['source']
        chunkId=r['chunk_id']
        chunkText=r['text']
        header=f"[{sourceFileName} #{chunkId}]"
        block=f"{header}\n{chunkText}"
        blocks.append(block)
        
    return "\n".join(blocks)

knowledgeBaseServer.run(show_banner=False)