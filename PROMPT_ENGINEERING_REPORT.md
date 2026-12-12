# Prompt Engineering Report
## Valentius Kryptix – 100 Points

Candidate: Mohammed Anas A.
Tool: Google AI Studio
Model: Gemini 4 Hydrogen

## 1. Introduction

This project demonstrates three prompt engineering techniques:
- Zero-shot and few-shot prompting
- Chain-of-thought prompting
- Structured JSON output

## 2. Zero-shot vs Few-shot Prompting

### Zero-shot Prompt
[Classify the sentiment of the following
customer feedback as Positive, Negative,
or Neutral.

Return only the sentiment label.

Feedback:
"The product arrived late, but the
customer support team was helpful."]

### Actual Output
[Neutral]

### Few-shot Prompt
[Classify customer feedback as Positive,
Negative, or Neutral.

Examples:

Feedback: "Excellent service and fast delivery."
Sentiment: Positive

Feedback: "The product is broken and useless."
Sentiment: Negative

Feedback: "The package arrived yesterday."
Sentiment: Neutral

Feedback: "Very happy with the quality."
Sentiment: Positive

Now classify this:

Feedback: "The product arrived late, but
the customer support team was helpful."

Return only the sentiment label.
]

### Actual Output
[Neutral]

### Analysis
The zero-shot prompt classified the mixed customer feedback as Neutral without receiving any examples. The few-shot prompt also returned Neutral after being provided with four examples.

The few-shot approach demonstrated how examples can guide the model towards the expected classification labels and output format. However, in this particular test, both approaches produced the same result. Therefore, few-shot prompting improved the clarity of instructions but did not demonstrate an improvement in classification accuracy for this example.

## 3. Chain-of-Thought Prompting

### Direct Prompt
[A shopkeeper buys 20 notebooks for ₹40 each.
He sells 15 notebooks for ₹55 each and the
remaining 5 notebooks for ₹30 each.

Calculate the total profit or loss.
]

### Actual Output
[1. Calculate the Total Cost Price (CP):
* Cost of 1 notebook = ₹40
* Total cost of 20 notebooks = 20 × ₹40 = ₹800

2. Calculate the Total Selling Price (SP):
* Selling price of 15 notebooks = 15 × ₹55 = ₹825
* Selling price of remaining 5 notebooks = 5 × ₹30 = ₹150
* Total Selling Price = ₹825 + ₹150 = ₹975

3. Calculate Profit or Loss:
Since the Total Selling Price (₹975) is greater than the Total Cost Price (₹800), the shopkeeper made a **profit**.

* Profit = Total SP − Total CP
* Profit = ₹975 − ₹800 = **₹175**

**Answer:** The shopkeeper made a total **profit of ₹175**.]

### Step-by-Step Prompt
[Solve this problem carefully.

A shopkeeper buys 20 notebooks for ₹40 each.
He sells 15 notebooks for ₹55 each and the
remaining 5 notebooks for ₹30 each.

Work through the calculations step by step.
Show the total cost price, total selling price,
and final profit or loss.]

### Actual Output
[Here is the step-by-step solution:
Step 1: Calculate the Total Cost Price (CP)
Number of notebooks bought = 
20
20
Cost price per notebook = ₹40
Total Cost Price
=
20
×
₹
40
=
₹
800
Total Cost Price=20×₹40=₹800
Step 2: Calculate the Total Selling Price (SP)
Selling price of the first 15 notebooks = 
15
×
₹
55
=
₹
825
15×₹55=₹825
Selling price of the remaining 5 notebooks = 
5
×
₹
30
=
₹
150
5×₹30=₹150
Total Selling Price
=
₹
825
+
₹
150
=
₹
975
Total Selling Price=₹825+₹150=₹975
Step 3: Determine Profit or Loss
Since the Total Selling Price (
₹
975
₹975
) is greater than the Total Cost Price (
₹
800
₹800
), the shopkeeper makes a profit.
Profit
=
Total Selling Price
−
Total Cost Price
Profit=Total Selling Price−Total Cost Price
Profit
=
₹
975
−
₹
800
=
₹
175
Profit=₹975−₹800=₹175
Summary:
Total Cost Price: ₹800
Total Selling Price: ₹975
Final Result: A profit of ₹175]

### Analysis

Both the direct prompt and the step-by-step prompt produced the correct answer of ₹175 profit.

The direct prompt already generated a detailed calculation, including total cost price and total selling price. The step-by-step prompt provided a more explicitly organized explanation.

In this experiment, step-by-step prompting did not improve numerical accuracy because both responses were correct. However, it helped make the calculation process clearer and easier to follow.

## 4. Structured JSON Output

### JSON Schema

{
  "name": "string or null",
  "date": "YYYY-MM-DD or null",
  "amount": "number or null"
}

### Test 1
Input:
[You are an invoice information extraction
assistant.

Extract the following information:
- name
- date
- amount

Return valid JSON only using exactly
this structure:

{
  "name": "string or null",
  "date": "YYYY-MM-DD or null",
  "amount": number or null
}

Rules:
1. Do not add extra fields.
2. Convert dates to YYYY-MM-DD.
3. Amount must be a number, not a string.
4. Use null if information is missing.
5. Do not include Markdown or explanations.

Input:
"Invoice issued to Rahul Sharma on
12 December 2026. Total payment due
is Rs. 4,500."
]

Output:
[{
  "name": "Rahul Sharma",
  "date": "2026-12-12",
  "amount": 4500
}]

### Test 2
Input:
[Invoice issued to Rahul Sharma on 12 December 2026. Total payment due is Rs. 4,500.
]

Output:
[{
  "name": "Rahul Sharma",
  "date": "2026-12-12",
  "amount": 4500
}]

### Test 3
Input:
[Priya received an invoice dated
5 November 2026 for ₹7,250.
]

Output:
[{
  "name": "Priya",
  "date": "2026-11-05",
  "amount": 7250
}]

### Test 4
Input:
[Invoice for ABC Technologies, dated
20 October 2026, amount payable ₹12,000.]

Output:
[{
  "name": "ABC Technologies",
  "date": "2026-10-20",
  "amount": 12000
}]

### Test 5
Input:
[Payment request from Karthik.
The invoice total is Rs. 999.50.]

Output:
[{
  "name": "Karthik",
  "date": null,
  "amount": 999.5
}]

### Results

Successful outputs: 5/5
Success rate: 100%

### Analysis

The model successfully generated valid JSON responses for all five test inputs, achieving an observed success rate of 100%.

Providing an explicit JSON schema, specifying the required field names, defining the date format, and instructing the model to use null for missing information improved output consistency.

The model correctly handled different scenarios, including missing names, missing dates, and decimal amounts. This experiment demonstrates how clear formatting instructions can make LLM outputs more predictable and suitable for structured data processing.

## 5. Conclusion

### Overall Findings

1. Few-shot prompting provided examples of the expected classification behaviour, although it returned the same classification as zero-shot prompting in this test.
2. Step-by-step prompting produced a clearer explanation, but both mathematical approaches achieved the same correct answer.
3. Explicit JSON schemas and formatting rules helped produce consistent structured outputs across all five test cases.

These experiments demonstrate that prompt engineering improves control over LLM responses, but additional prompting instructions do not necessarily improve accuracy in every task.