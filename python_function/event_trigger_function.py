import logging
import json
import azure.functions as func

def main(event: func.EventGridEvent):
    data = event.get_json()
    logging.info(f"Received file event: {data}")

    # Validate metadata
    file_url = data.get("url")
    if not file_url:
        logging.error("Invalid Event Data")
        return

    # TODO: Push message to Service Bus Queue
    logging.info(f"File ready for ingestion: {file_url}")
