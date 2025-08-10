from signalbot import Command, Context, AIInterface
import logging
from pathlib import Path

# The client gets the API key from the environment variable `GEMINI_API_KEY`.


class AiQueryCommand(Command):
    def __init__(self):
        super().__init__()
        self.ai_interface = AIInterface()

    async def handle(self, c: Context):

        if c.message.text != None: 
            if "@grok" in c.message.text.lower():
                input_text = c.message.text.replace("@grok", "").strip()
                if(c.message.quote != None):
                    quote_text = c.message.quote.replace("@grok", "").strip()
                    input_text = quote_text+ "\n" + input_text
                if(c.message.attachments_local_filenames != []):
                    logging.info(f"Attachments: {c.message.attachments_local_filenames}")
                    filename = c.message.attachments_local_filenames[0]
                    if(filename.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff', '.bmp', '.gif'))):
                        response_text = await self.ai_interface.generate_file_response(input_text, filename)
                    else:
                        response_text = "Error: Unsupported file type. Please send an image."
                else:
                    response_text = await self.ai_interface.generate_response(input_text)
                if response_text:
                    await c.send(response_text)
                else:
                    await c.send("Sorry, I couldn't generate a response.")            