import runpod
import time


def handler(job):
    job_intput = job["input"]
    prompt = job_input.get("prompt")
    seconds = job_intput.get("seconds", 0)

    # Simulate processing time
    time.sleep(seconds)

    return prompt


runpod.serverless.start({"handler": handler})

