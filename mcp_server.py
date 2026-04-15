from mcp.server.fastmcp import FastMCP
from google.cloud import bigquery
from pydantic import Field

# Initialize FastMCP and the BigQuery Client
mcp = FastMCP("BigQuery-Explorer")
bq_client = bigquery.Client(project="bionic-comfort-493320-p8")

@mcp.resource("bigquery://shakespeare/schema")
def get_shakespeare_schema() -> str:
    """Returns the schema of the Shakespeare public table."""
    table = bq_client.get_table("bigquery-public-data.samples.shakespeare")
    schema_info = [f"{field.name}: {field.field_type}" for field in table.schema]
    return "Table Schema:\n" + "\n".join(schema_info)

@mcp.tool()
def search_shakespeare(word: str = Field(description="The word to search for in the Shakespeare dataset")):
    """Searches the public Shakespeare dataset for word frequencies."""
    
    # Using a public dataset so we can verify the connection immediately
    QUERY = f"""
        SELECT word, word_count, corpus
        FROM `bigquery-public-data.samples.shakespeare`
        WHERE word = '{word.lower()}'
        LIMIT 5
    """
    
    try:
        query_job = bq_client.query(QUERY)
        results = query_job.result()
        
        rows = [f"{row.word} appeared {row.word_count} times in {row.corpus}" for row in results]
        return "\n".join(rows) if rows else f"No results for '{word}'."
    except Exception as e:
        return f"BigQuery Error: {str(e)}"

if __name__ == "__main__":
    mcp.run()