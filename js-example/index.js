const OpenAI = require('openai');

// Initialize the client
const client = new OpenAI();

async function helloWorld() {
    const completion = await client.chat.completions.create({
        model: "gpt-3.5-turbo",
        messages: [
            { role: "user", content: "Say Hello World!" }
        ]
    });
    console.log(completion.choices[0].message.content);
}

// Run the task
helloWorld().catch(console.error);