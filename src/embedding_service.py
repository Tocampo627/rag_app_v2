import json

from src.config import AWS_REGION, EMBED_MODEL_ID
import boto3

class EmbeddingService:
    def __init__(self, client=None):
        self.client = client or boto3.client("bedrock-runtime", region_name=AWS_REGION)


    def embed(self, text: str) -> list[float]:
        response = self.client.invoke_model(
            modelId=EMBED_MODEL_ID,
            contentType="application/json",
            accept="application/json",
            body=json.dumps({"inputText": text}),
        )
        return json.loads(response["body"].read())["embedding"]


