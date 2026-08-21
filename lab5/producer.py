import requests
from azure.eventhub import EventHubProducerClient, EventData

n_events = int(dbutils.widgets.get("n_events"))
contact_info = dbutils.widgets.get("contact_info")

secret_scope = "default2"
connection_string = dbutils.secrets.get(secret_scope, "jmizera-evh-cs")
eventhub_name = "jmizera_evh"

stream_url = "https://stream.wikimedia.org/v2/stream/recentchange"
headers = {"User-Agent": f"DatabricksWikiStreamBot/2.0 ({contact_info})"}

with EventHubProducerClient.from_connection_string(conn_str=connection_string, eventhub_name=eventhub_name) as producer:
    with requests.get(stream_url, headers=headers, stream=True) as response:
        event_batch = producer.create_batch()
        events_captured = 0

        for line in response.iter_lines():
            if line:
                line = line.decode("utf-8")
                if line.startswith("data: "):
                    event_payload = line[6:]
                    try:
                        event_batch.add(EventData(event_payload))
                        events_captured += 1
                    except ValueError:
                        producer.send_batch(event_data_batch=event_batch)
                        event_batch = producer.create_batch()
                        event_batch.add(EventData(event_payload))
                        events_captured += 1

            if events_captured >= n_events:
                break

        if len(event_batch) > 0:
            producer.send_batch(event_data_batch=event_batch)