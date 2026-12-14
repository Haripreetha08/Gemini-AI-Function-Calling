import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError(
        "GEMINI_API_KEY is not set. Add it to the .env file."
    )

# Connect to Gemini
client = genai.Client(api_key=api_key)
model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

print("Gemini connection initialized!")

orders = {
    "A123": {
        "status": "Shipped",
        "delivery": "12 December"
    },
    "A124": {
        "status": "Processing",
        "delivery": "15 December"
    },
    "A125": {
        "status": "Delivered",
        "delivery": "8 December"
    }
}


def lookup_order_status(order_id):

    order_id = order_id.upper()

    if order_id in orders:
        return orders[order_id]

    else:
        return {"error": "Order ID not found"}

# Define the function declaration

function_declaration = types.FunctionDeclaration(
    name="lookup_order_status",

    description="Finds the delivery status of an order using its order ID.",

    parameters_json_schema={
        "type": "object",
        "properties": {
            "order_id": {
                "type": "string",
                "description": "The customer's order ID"
            }
        },
        "required": ["order_id"]
    }
)
# Register the function as a Gemini tool

tool = types.Tool(
    function_declarations=[function_declaration]
)

print("Function declaration registered successfully!")

# Get input from the user
user_prompt = input("Ask about your order: ")

# Send question to Gemini

user_prompt_content = types.Content(
    role="user",
    parts=[
        types.Part.from_text(text=user_prompt)
    ]
)
response = client.models.generate_content(
    model=model,
    contents=user_prompt_content,
    config=types.GenerateContentConfig(
        tools=[tool]
    )
)

# Check whether Gemini requested a function
function_calls = response.function_calls

if function_calls:

    for function_call in function_calls:

        print("\n--- Tool Call Requested ---")
        print("Function:", function_call.name)
        print("Arguments:", function_call.args)

        # Execute the requested Python function
        if function_call.name == "lookup_order_status":

            function_result = lookup_order_status(
                **function_call.args
            )

        else:
            function_result = {"error": "Unknown function"}

        print("\n--- Python Function Result ---")
        print(function_result)

        # Send the function result back to Gemini
        function_response_part = types.Part.from_function_response(
            name=function_call.name,
            response={"result": function_result}
        )

        tool_response_content = types.Content(
            role="user",
            parts=[function_response_part]
        )

        
        # Generate the final AI response
        final_response = client.models.generate_content(
         model=model,
         contents=[
        user_prompt_content,
        response.candidates[0].content,
        tool_response_content
      ],
    config=types.GenerateContentConfig(
        tools=[tool]
    )
)
        print("\n--- Final AI Answer ---")
        print(final_response.text)

else:
    print("\n--- AI Answer ---")
    print(response.text)

