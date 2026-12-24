from django.test import TestCase

# Create your tests here.
import json
import base64
import io
import json
from PIL import Image
from django.urls import reverse
from pathlib import Path

class EndpointTests(TestCase):
    def test_tutor_response_success(self):
        url = reverse("tutor:responses")
        
        image_path=Path(__file__).resolve().parent/"test_assets"/"mathworksheet.jpg"
        with open(image_path,"rb") as img_file:
            b64_str=base64.b64encode(img_file.read()).decode("utf-8")
            
        payload={
            "image":f"data:image/jpeg;base64,{b64_str}"
        }
        response=self.client.post(
            url,
            data=json.dumps(payload),
            content_type="application/json"
        )
                # Consume and decode the stream
        full_text = b"".join(response.streaming_content).decode("utf-8")
        
        # Output to the terminal
        print("\n--- Streamed Response ---")
        print(full_text)
        print("-------------------------\n")

        self.assertEqual(response.status_code,200)
        print("tutor response success")
        