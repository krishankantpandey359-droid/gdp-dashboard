from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def test_clearing_country_selection_shows_warning():
    app = AppTest.from_file(str(ROOT / "streamlit_app.py")).run()
    assert not app.exception

    selector = next(
        widget
        for widget in app.multiselect
        if widget.label == "Which countries would you like to view?"
    )
    selector.set_value([]).run()

    assert not app.exception
    assert any(
        "Select at least one country" in message.value
        for message in app.warning
    )
