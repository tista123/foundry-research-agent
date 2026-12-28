from agent.validation import validate_quote


passages = [
    "AI-assisted documentation may reduce administrative workload.",
    "Further clinical studies are needed to establish effectiveness."
]

quotes = [
    "reduce administrative workload",
    "reduce workload by 50%",
    "Further clinical studies are needed",
    "AI systems eliminate documentation errors"
]

for quote in quotes:

    result = validate_quote(
        quote,
        passages
    )

    print(f"{quote}: {result}")