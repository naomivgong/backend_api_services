Mock Verkada Pair-Programming Question (Brand New)

“Let’s build a small in-memory rate limiter.”

You can use any language you like.
Please run the code locally as you build it.

Your Task

Implement a simple rate limiting service.
The service should track API calls per user and enforce basic throttling.

A user is represented by a user_id string.

Your API should support:
1. Record an API call

POST /users/{user_id}/record

This increments that user’s API call count.

Return the current count.

2. Get a user’s API call count

GET /users/{user_id}

If no record exists yet for this user, return 0.

3. Reset a user’s count

POST /users/{user_id}/reset

Sets the user’s count back to 0.

State Management Requirement

Your data should be stored in memory, not persisted.

You should structure your code so that it is:

clean

maintainable

extendable

(“We care a lot about that.”)

🔥 Concurrency Requirement

Add an endpoint:

4. Bulk record calls

POST /users/bulk-record

The body will contain a list of user_id strings.

For each user ID, increment their count in parallel, using either:

threads, or

async tasks

(similar to the previous task)

Simulate API latency by adding a 50–150ms delay per call.

Return a dictionary of user → updated count.