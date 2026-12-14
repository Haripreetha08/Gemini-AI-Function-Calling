# Gemini AI Function Calling

## Project Overview
This project demonstrates AI Function Calling using Python and the Google Gemini API.

The application allows Gemini to identify when a user needs order information, call a Python function to retrieve the order status, and generate a final natural-language response.

## Technologies Used
- Python
- Google Gemini API
- Google GenAI SDK
- python-dotenv

## Features
- Order status lookup using an order ID.
- Gemini tool/function calling.
- Python function execution.
- Sending tool results back to Gemini.
- Generating a final AI response.

## How It Works
1. The user enters an order-related question.
2. Gemini identifies the appropriate function.
3. Python executes the requested function.
4. The function returns the order details.
5. Gemini uses the result to generate the final answer.

## How to Run

1. Install Python.
2. Install the required packages:

   `pip install -r requirements.txt`

3. Create a `.env` file and add your Gemini API key:

   `GEMINI_API_KEY=your_api_key`

4. Run the application:

   `python main.py`

## Example Output

User Query: What's the status of order A123?

Tool Result: Shipped, delivery 12 December.

Final AI Answer: Your order A123 has been shipped and is scheduled for delivery on 12 December.
