# Campus Shuttle Crowd Ranking

## Chosen Problem

Rank shuttle stops by how many people are waiting.
The busiest stop comes first, so users can decide where to send an extra shuttle.
Users can enter and change the data.

## Chosen Algorithm

I chose Merge Sort because its split and merge steps are easy to show.

Stops are sorted by crowd count, highest first.
Equal counts keep the original input order.
The input does not need to be sorted.

Each stop has a name and an integer crowd count.
Names cannot be empty. Counts must be 0 or higher.
Wrong input shows an error message.

## Problem Breakdown & Computational Thinking

- Decomposition: Check input, split the list, merge the parts, and show the ranking.
- Pattern Recognition: Repeat splitting and comparing the next stop from each part.
- Abstraction: Show names, counts, and sorting steps. Hide internal code details.
- Algorithm Design: Input → check → Merge Sort → show steps → final ranking.

## Visual Simulation

Start begins the simulation. Next Step shows the next step. Reset clears it.

Blue and orange show the two parts being compared.
Green shows the merged result.
A short message explains each step.

## Flowchart

```mermaid
flowchart TD
    A[Enter stops and counts] --> B{Valid input?}
    B -- No --> C[Show error]
    C --> A
    B -- Yes --> D[Merge Sort and record steps]
    D --> E[Show steps]
    E --> F[Show ranking and busiest stop]
```

## Demo

[Try the live demo on Hugging Face](https://huggingface.co/spaces/FATE0313/cisc121-shuttle-ranking)

Merge Sort comparing two stops.

![Comparing two stops](screenshots/compare-step.png)

Final ranking.

![Final ranking](screenshots/final-ranking.png)

## Steps to Run

In the project folder, run these commands.

```bash
python -m pip install -r requirements.txt
python app.py
```

Open the link shown in the terminal. Enter one stop per line, like `Library, 18`. Click **Start**, then **Next Step** to see the sorting process.

## Testing

| Input | Expected | Actual |
|---|---|---|
| Default four stops | Residence, Main Gate, Library, Gym | The app showed the same order, with Residence first at 35 people. |
| `Library, -2` | Show an error for line 1 | The app asked for a whole number of 0 or more. |
| `Library, 7` and `Gym, 7` | Keep Library before Gym because the counts are equal. | Library (7), then Gym (7). |
| `Library, 18` and `Gym, 0` | Accept zero and place Gym after Library. | Library (18), then Gym (0). |
| Empty input | Ask for at least one shuttle stop. | The app returned "Enter at least one shuttle stop." |

![Error shown for a negative crowd count](screenshots/invalid-input.png)

## Author & AI Acknowledgment

Author: Michael Chewang

I used  Copilot to draft a small Gradio example for the Next Step button and explain how gr.State remembers the current step. I adapted the example to display the split, compare, and merge steps from my Merge Sort function. I used the W10L1 lecture notes to check the sorting logic and made the app rank stops from highest to lowest crowd count. When two stops have the same count, the merge takes the left stop first so they stay in their original input order. I also asked Copilot for test ideas and ran the tests myself. I checked the final ranking for the default inputs, tried two stops with the same count, confirmed that zero was accepted, and checked that a negative count showed an error. Finally, I used Copilot to shorten my README draft and added my own screenshots and test results.
I also used AI to review my README draft and suggest grammar corrections and more academic wording. I reviewed the suggestions and chose which edits to keep.

## References

- W10L1, pp. 55 and 80. Merge Sort recursion, splitting, and merging with two indexes.
- W10L2, p. 11. Merge Sort stability when two stops have the same crowd count.
- W4L2, p. 22. List copying, `append()`, and `extend()`.
- W3L3, p. 12. `enumerate()` for looping with indexes, used here to number input lines.
- W5L2, p. 50. `strip()` to clean up stop names and counts.
- W4L1, p. 27. Catching `ValueError` for bad input.
- W11L2, pp. 10 and 25. Testing edge cases and checking expected results.
- Python docs on [string methods](https://docs.python.org/3/library/stdtypes.html#string-methods) for `splitlines()`, `partition()`, and `isdecimal()`, and [HTML escaping](https://docs.python.org/3/library/html.html#html.escape) for displaying stop names.
- Gradio docs on [Blocks](https://gradio.app/docs/gradio/blocks) and [session state](https://gradio.app/guides/state-in-blocks#session-state) for the buttons, the steps, and the current step number.
- Hugging Face docs on [deploying Gradio apps to Spaces](https://huggingface.co/docs/hub/en/spaces-sdks-gradio).
