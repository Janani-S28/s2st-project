from transformers import pipeline
from transformers.pipelines import SUPPORTED_TASKS
import traceback

print("Available tasks:", list(SUPPORTED_TASKS.keys()))
try:
    print("Loading translator with 'translation'...")
    # Try using text2text-generation as it is more robust
    task = "text2text-generation" 
    print(f"Using task: {task}")
    translator = pipeline(task, model="Helsinki-NLP/opus-mt-en-fr")
    print("Translator loaded!")
except Exception as e:
    print(f"Failed: {e}")
    traceback.print_exc()
