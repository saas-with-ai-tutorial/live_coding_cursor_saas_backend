import litellm
from pydantic import BaseModel


class ToDo(BaseModel):
    title: str
    description: str
    due_date: str
    priority: str
    status: str
    category: str
    tags: list[str]


response = litellm.completion(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant that can help me with my tasks."},
        {"role": "user", "content": "I need to buy groceries."},
    ],
    response_format=ToDo,
)

print(response.choices[0].message.content)