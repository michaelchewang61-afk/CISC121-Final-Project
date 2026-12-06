import os

from html import escape

import gradio as gr


def merge_sort(stops, steps=None):
    # A list with one stop is already in order.
    if len(stops) <= 1:
        return stops[:]

    middle = len(stops) // 2
    left_half = stops[:middle]
    right_half = stops[middle:]

    if steps is not None:
        steps.append(("Split", left_half, right_half, []))

    left = merge_sort(left_half, steps)
    right = merge_sort(right_half, steps)

    merged = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        # Save a copy of the current step for the demo.
        if steps is not None:
            steps.append(("Compare", left[i:], right[j:], merged[:]))

        # Pick from the left when counts are equal.
        if left[i][1] >= right[j][1]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Add any stops left in either half.
    merged.extend(left[i:])
    merged.extend(right[j:])

    if steps is not None:
        steps.append(("Merged", [], [], merged[:]))

    return merged


def parse_stops(text):
    stops = []

    for line_number, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue

        # Each line has a stop name and a crowd count.
        name, comma, count = line.partition(",")
        name = name.strip()
        count = count.strip()

        if not comma or not name:
            raise ValueError(f"Line {line_number}: use the format Library, 18.")

        # Zero is allowed. Negative numbers and decimals are not.
        if not count.isdecimal():
            raise ValueError(f"Line {line_number}: enter a whole number of 0 or more.")

        stops.append([name, int(count)])

    if not stops:
        raise ValueError("Enter at least one shuttle stop.")

    return stops


def cards(title, stops, color, highlight=False):
    if not stops:
        return ""

    items = []
    for index, (name, count) in enumerate(stops):
        border = "2px solid transparent"
        if highlight and index == 0:
            border = "2px solid #243247"
        items.append(
            f'<span style="padding:6px 10px;border-radius:8px;'
            f'background:{color};color:#17202a;border:{border}">'
            f'{escape(name)} · {count}</span>'
        )

    return (
        f"<p><b>{title}</b></p>"
        '<div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:16px">'
        + "".join(items)
        + "</div>"
    )


def show_step(steps, index):
    kind, left, right, merged = steps[index]
    view = f"<h3>Step {index + 1} of {len(steps)} · {kind}</h3>"

    if kind == "Split":
        view += "<p>Split the current list into two parts.</p>"
    elif kind == "Compare":
        view += (
            "<p>Compare the two outlined stops. The higher count goes next. "
            "If the counts are equal, the stop from the left goes next.</p>"
        )
    elif kind == "Merged":
        view += "<p>The two parts are now merged.</p>"
    else:
        name, count = merged[0]
        view += f"<p>Top-ranked stop: <b>{escape(name)}</b> ({count} waiting).</p>"

    view += cards("Left", left, "#dbeafe", kind == "Compare")
    view += cards("Right", right, "#ffedd5", kind == "Compare")
    title = "Highest to lowest" if kind == "Final ranking" else "Merged"
    view += cards(title, merged, "#dcfce7")
    return view


def start(text):
    try:
        stops = parse_stops(text)
    except ValueError as error:
        return None, f'<p role="alert">{escape(str(error))}</p>'

    # Save the steps so the user can go through them one at a time.
    steps = []
    ranking = merge_sort(stops, steps)
    steps.append(("Final ranking", [], [], ranking))
    return (steps, 0), show_step(steps, 0)


def next_step(session):
    if session is None:
        return reset()

    steps, index = session
    index = min(index + 1, len(steps) - 1)
    return (steps, index), show_step(steps, index)


def reset():
    return None, "<p>Enter your stops and click Start.</p>"


with gr.Blocks(title="Campus Shuttle Crowd Ranking") as demo:
    gr.Markdown("# Campus Shuttle Crowd Ranking")
    stops_input = gr.Textbox(
        label="Shuttle stops and crowd counts",
        info="One stop per line. Use the format Library, 18.",
        value="Library, 18\nResidence, 35\nGym, 12\nMain Gate, 27",
        lines=5,
    )
    with gr.Row():
        start_button = gr.Button("Start", variant="primary")
        next_button = gr.Button("Next Step")
        reset_button = gr.Button("Reset")

    # Keep the steps and current position separate for each user.
    session = gr.State()
    output = gr.HTML(reset()[1])

    start_button.click(start, stops_input, [session, output])
    next_button.click(next_step, session, [session, output])
    reset_button.click(reset, outputs=[session, output])


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=int(os.environ.get("PORT", 7860)),
    )
