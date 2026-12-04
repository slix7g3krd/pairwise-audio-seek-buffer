import pytest
import mobile.audioseek as mod

CASES = [
    ("ask_preview_split", (1,)),
    ("ask_buffer_ranges", (1,)),
    ("ask_seek_gen", (1,)),
    ("ask_resume_latest", (1,)),
    ("ask_end_reset", (1,)),
    ("ask_single_source", (1,)),
    ("load_audioseek", (1,)),
    ("build_audioseek", (1,)),
    ("render_audioseek", (1,)),
    ("validate_audioseek", (1,)),
    ("metrics_audioseek", (1,)),
    ("audit_audioseek", (1,)),
    ("fallback_audioseek", (1,)),
    ("determinism_audioseek", (1,)),
    ("replay_audioseek", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
