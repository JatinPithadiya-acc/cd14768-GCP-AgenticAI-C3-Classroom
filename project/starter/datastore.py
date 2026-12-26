import os

from google.api_core.client_options import ClientOptions
from google.api_core.exceptions import GoogleAPICallError
from google.cloud import discoveryengine_v1 as discoveryengine


# --------------------------------------------------
# Vertex AI Search Datastore
# --------------------------------------------------

# Based on Google's official Vertex AI Search example:
# https://cloud.google.com/generative-ai-app-builder/docs/samples/genappbuilder-search
#
# Adaptations:
# 1. Added content search specifications.
# 2. Added snippet extraction.
# 3. Converted results into a list of strings.
# 4. Added a tool function for Google ADK integration.
# 5. Added environment-variable configuration.


def search(
    project_id: str,
    location: str,
    data_store_id: str,
    search_query: str,
) -> list[str]:
    """
    Search a Vertex AI Search datastore.

    Args:
        project_id: Google Cloud project ID.
        location: Datastore location (global, us, eu).
        data_store_id: Vertex AI Search data store ID.
        search_query: Customer's search query.

    Returns:
        List of strings containing relevant document
        snippets and search results.
    """

    # Configure API endpoint
    client_options = (
        ClientOptions(
            api_endpoint=f"{location}-discoveryengine.googleapis.com"
        )
        if location != "global"
        else None
    )

    # Create Vertex AI Search client
    client = discoveryengine.SearchServiceClient(
        client_options=client_options
    )

    # Define serving configuration
    serving_config = (
        f"projects/{project_id}/locations/{location}"
        f"/collections/default_collection/dataStores/{data_store_id}"
        "/servingConfigs/default_search"
    )

    # --------------------------------------------------
    # Configure content search specifications
    # --------------------------------------------------

    content_search_spec = discoveryengine.SearchRequest.ContentSearchSpec(
        snippet_spec=discoveryengine.SearchRequest.ContentSearchSpec.SnippetSpec(
            return_snippet=True
        ),
        summary_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec(
            summary_result_count=3,
            include_citations=True,
        ),
    )

    # --------------------------------------------------
    # Create search request
    # --------------------------------------------------

    request = discoveryengine.SearchRequest(
        serving_config=serving_config,
        query=search_query,
        page_size=5,
        content_search_spec=content_search_spec,
        query_expansion_spec=discoveryengine.SearchRequest.QueryExpansionSpec(
            condition=(
                discoveryengine.SearchRequest.QueryExpansionSpec.Condition.AUTO
            )
        ),
        spell_correction_spec=(
            discoveryengine.SearchRequest.SpellCorrectionSpec(
                mode=discoveryengine.SearchRequest.SpellCorrectionSpec.Mode.AUTO
            )
        ),
    )

    # Execute Vertex AI Search
    page_result = client.search(request=request)

    # --------------------------------------------------
    # Process search results
    # --------------------------------------------------

    results = []

    for result in page_result:

        document = result.document

        # Convert protobuf document data to dictionary
        document_data = (
            discoveryengine.Document.to_dict(document)
        )

        derived_data = document_data.get(
            "derived_struct_data", {}
        )

        # Extract document title
        title = derived_data.get(
            "title",
            document_data.get("id", "Unknown document")
        )

        # Extract snippets
        snippets = derived_data.get("snippets", [])

        for snippet in snippets:

            snippet_text = snippet.get(
                "snippet", ""
            )

            if snippet_text:
                results.append(
                    f"Document: {title}\n"
                    f"Content: {snippet_text}"
                )

        # Fallback when snippets are unavailable
        if not snippets:

            results.append(
                f"Document: {title}\n"
                f"Content: {document_data.get('struct_data', {})}"
            )

    if not results:
        return [
            "No relevant information was found "
            "in Betty's Bird Boutique datastore."
        ]

    return results


# --------------------------------------------------
# Google ADK Datastore Tool
# --------------------------------------------------

def search_datastore_tool(search_query: str) -> list[str]:
    """
    Search Betty's Bird Boutique internal datastore.

    Use this tool for questions about:
    - Store opening hours
    - Store location
    - Betty and the shop's history
    - Store policies
    - Customer service information

    Args:
        search_query: Question or search phrase.

    Returns:
        Relevant information retrieved from
        the Vertex AI Search datastore.
    """

    # Read configuration from environment variables
    project_id = os.environ.get(
        "DATASTORE_PROJECT_ID"
    ) or os.environ.get(
        "VERTEX_AI_SEARCH_PROJECT_ID"
    ) or os.environ.get(
        "GOOGLE_CLOUD_PROJECT",
        ""
    )

    data_store_id = os.environ.get(
        "DATASTORE_ID"
    ) or os.environ.get(
        "DATASTORE_ENGINE_ID"
    ) or os.environ.get(
        "VERTEX_AI_SEARCH_ENGINE_ID",
        ""
    )

    location = os.environ.get(
        "DATASTORE_LOCATION"
    ) or os.environ.get(
        "VERTEX_AI_SEARCH_LOCATION",
        "global"
    )

    if not project_id:
        return [
            "Datastore configuration error: "
            "GOOGLE_CLOUD_PROJECT is not set."
        ]

    if not data_store_id:
        return [
            "Datastore configuration error: "
            "DATASTORE_ID is not set."
        ]

    # Call the search function
    try:
        return search(
            project_id=project_id,
            location=location,
            data_store_id=data_store_id,
            search_query=search_query
        )
    except GoogleAPICallError as exc:
        return [
            "Datastore search failed. "
            f"The retrieval service returned {type(exc).__name__}: {exc}. "
            "Check the project, data store ID, location, and application credentials."
        ]